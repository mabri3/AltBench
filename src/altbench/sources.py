"""Direct source acquisition and provider-neutral web search for AltBench."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import UTC, datetime
from hashlib import sha256
from html.parser import HTMLParser
import ipaddress
from pathlib import PurePosixPath
import re
import socket
from typing import Callable
from urllib.parse import urljoin, urlsplit, urlunsplit

import httpx

from .contracts import SourceInput, SourceRecord


_TEXTUAL_MEDIA_TYPES = {
    "application/json",
    "application/xml",
    "application/xhtml+xml",
}


class _VisibleTextParser(HTMLParser):
    """Small dependency-free HTML-to-text projection for fetched web pages."""

    _BREAK_TAGS = frozenset({"article", "br", "div", "h1", "h2", "h3", "h4", "h5", "h6", "li", "p", "section", "tr"})
    _IGNORED_TAGS = frozenset({"noscript", "script", "style"})
    _CHROME_TAGS = frozenset({"nav", "aside", "header", "footer"})
    _VOID_TAGS = frozenset({
        "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr",
    })

    def __init__(self, *, prefer_content_main: bool = False) -> None:
        super().__init__(convert_charrefs=True)
        self._parts: list[str] = []
        self._target_parts: list[str] = []
        self._ignored_depth = 0
        self._target_depth = 0
        self._target_tags: list[str] = []
        self._target_found = False
        self._chrome_depth = 0
        self._prefer_content_main = prefer_content_main

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        lowered = tag.casefold()
        if lowered in self._IGNORED_TAGS:
            self._ignored_depth += 1
        attrs_by_name = {name.casefold(): (value or "") for name, value in attrs}
        content_main = attrs_by_name.get("id", "").casefold() == "content__main"
        if not self._target_found and (content_main or (lowered == "main" and not self._prefer_content_main)):
            self._target_found = True
            self._target_depth = 1
            self._target_tags = [lowered]
        elif self._target_found and self._target_depth and lowered not in self._VOID_TAGS:
            self._target_depth += 1
            self._target_tags.append(lowered)
        if self._target_found and lowered in self._CHROME_TAGS:
            self._chrome_depth += 1
        if not self._ignored_depth and lowered in self._BREAK_TAGS:
            self._parts.append("\n")
            if self._target_found and self._target_depth and not self._chrome_depth:
                self._target_parts.append("\n")

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Keep self-closing void elements from closing the selected target."""
        if tag.casefold() in self._VOID_TAGS:
            self.handle_starttag(tag, attrs)
            return
        super().handle_startendtag(tag, attrs)

    def handle_endtag(self, tag: str) -> None:
        lowered = tag.casefold()
        if lowered in self._IGNORED_TAGS and self._ignored_depth:
            self._ignored_depth -= 1
        if self._target_found and lowered in self._CHROME_TAGS and self._chrome_depth:
            self._chrome_depth -= 1
        if not self._ignored_depth and lowered in self._BREAK_TAGS:
            self._parts.append("\n")
            if self._target_found and self._target_depth and not self._chrome_depth:
                self._target_parts.append("\n")
        if self._target_tags and lowered == self._target_tags[-1]:
            self._target_tags.pop()
            self._target_depth -= 1

    def handle_data(self, data: str) -> None:
        if not self._ignored_depth:
            self._parts.append(data)
            if self._target_found and self._target_depth and not self._chrome_depth:
                self._target_parts.append(data)

    def text(self) -> str:
        parts = self._target_parts if self._target_found else self._parts
        return "\n".join(
            " ".join(line.split()) for line in "".join(parts).splitlines() if line.split()
        )


def _visible_text(content: str, media_type: str) -> str:
    if "html" not in media_type.casefold() and not content.lstrip().casefold().startswith("<!doctype html"):
        return content
    parser = _VisibleTextParser(
        prefer_content_main=bool(re.search(r"id\s*=\s*['\"]content__main['\"]", content, re.IGNORECASE))
    )
    parser.feed(content)
    parser.close()
    return parser.text()


def _utc_now() -> str:
    return datetime.now(UTC).isoformat().replace("+00:00", "Z")


def _source_id(kind: str, origin: str, final_url: str | None, digest: str) -> str:
    identity = "\0".join((kind, origin, final_url or "", digest))
    return "source-" + sha256(identity.encode("utf-8")).hexdigest()[:20]


def _default_name(url: str) -> str:
    parsed = urlsplit(url)
    filename = PurePosixPath(parsed.path).name
    return filename or parsed.hostname or "web source"


@dataclass
class SourceStore:
    """A small insertion-ordered, full-fidelity in-memory source collection."""

    _records: dict[str, SourceRecord] = field(default_factory=dict)

    def __init__(self, records: Iterable[SourceRecord] = ()) -> None:
        self._records = {}
        for record in records:
            self.add(record)

    def add(self, record: SourceRecord) -> None:
        existing = self._records.get(record.id)
        if existing is not None and existing != record:
            raise ValueError(f"source id {record.id!r} already refers to different content")
        self._records[record.id] = record

    def get(self, source_id: str) -> SourceRecord:
        try:
            return self._records[source_id]
        except KeyError as exc:
            raise ValueError(f"unknown source id {source_id!r}") from exc

    def records(self) -> tuple[SourceRecord, ...]:
        return tuple(self._records.values())

    def as_dict(self) -> dict[str, SourceRecord]:
        return dict(self._records)


class DirectSourceLoader:
    """Load user-selected URL or local-text sources with replayable provenance."""

    def __init__(
        self,
        *,
        timeout_seconds: float = 15.0,
        max_bytes: int = 5_000_000,
        max_redirects: int = 5,
        transport: httpx.BaseTransport | None = None,
        resolver: Callable[[str, int], Iterable[str]] | None = None,
    ) -> None:
        if timeout_seconds <= 0 or max_bytes < 1 or max_redirects < 0:
            raise ValueError("source loading limits must be positive")
        self.timeout_seconds = timeout_seconds
        self.max_bytes = max_bytes
        self.max_redirects = max_redirects
        self.transport = transport
        self.resolver = resolver or self._system_resolver

    def load(self, source: SourceInput) -> SourceRecord:
        if source.kind == "local_text":
            return self._load_local_text(source)
        return self._load_url(source)

    def _load_local_text(self, source: SourceInput) -> SourceRecord:
        text = source.value
        if not text.strip():
            raise ValueError("local source text must be non-empty")
        name = (source.name or "pasted text").strip() or "pasted text"
        if source.name is not None and not name.casefold().endswith((".md", ".txt")):
            raise ValueError("local source name must end in .txt or .md")
        digest = sha256(text.encode("utf-8")).hexdigest()
        origin = f"local:{name}"
        return SourceRecord(
            id=_source_id(source.kind, origin, None, digest),
            kind=source.kind,
            name=name,
            origin=origin,
            final_url=None,
            text=text,
            sha256=digest,
            loaded_at=_utc_now(),
        )

    def _load_url(self, source: SourceInput) -> SourceRecord:
        requested_url = source.value
        current_url = requested_url
        with httpx.Client(
            timeout=self.timeout_seconds,
            follow_redirects=False,
            transport=self.transport,
            trust_env=False,
        ) as client:
            for redirect_count in range(self.max_redirects + 1):
                connect_url, request_headers, extensions = self._validated_request_target(current_url)
                with client.stream(
                    "GET", connect_url, headers=request_headers, extensions=extensions
                ) as response:
                    if response.is_redirect:
                        if redirect_count == self.max_redirects:
                            raise ValueError("source exceeded redirect limit")
                        location = response.headers.get("location")
                        if not location:
                            raise ValueError("source redirect has no destination")
                        current_url = urljoin(current_url, location)
                        continue
                    response.raise_for_status()
                    # Preserve the user-visible URL, not the pinned connection
                    # address used to prevent a second DNS lookup.
                    final_url = current_url
                    declared_length = response.headers.get("content-length")
                    if declared_length is not None:
                        try:
                            declared_size = int(declared_length)
                        except ValueError:
                            declared_size = 0
                        if declared_size > self.max_bytes:
                            raise ValueError("source exceeds configured size limit")
                    raw = bytearray()
                    for chunk in response.iter_bytes():
                        raw.extend(chunk)
                        if len(raw) > self.max_bytes:
                            raise ValueError("source exceeds configured size limit")
                    media_type = response.headers.get("content-type", "text/plain").split(";", 1)[0].strip().casefold()
                    if not self._is_textual_media_type(media_type):
                        raise ValueError("source must be a UTF-8 text or HTML document")
                    try:
                        decoded = bytes(raw).decode(response.encoding or "utf-8")
                    except UnicodeDecodeError as exc:
                        raise ValueError("source must be valid text") from exc
                    text = _visible_text(decoded, media_type)
                    break
            else:
                raise AssertionError("bounded redirect loop must return or raise")
        if not text.strip():
            raise ValueError("source text must be non-empty")
        digest = sha256(text.encode("utf-8")).hexdigest()
        return SourceRecord(
            id=_source_id(source.kind, requested_url, final_url, digest),
            kind=source.kind,
            name=(source.name or _default_name(final_url)).strip() or _default_name(final_url),
            origin=requested_url,
            final_url=final_url,
            text=text,
            sha256=digest,
            loaded_at=_utc_now(),
        )

    def _validate_url(self, value: str) -> str:
        try:
            parsed = urlsplit(value)
            port = parsed.port
        except ValueError as exc:
            raise ValueError("source URL is invalid") from exc
        if (
            parsed.scheme.casefold() not in {"http", "https"}
            or not parsed.hostname
            or parsed.username is not None
            or parsed.password is not None
            or port == 0
            or any(character.isspace() or ord(character) < 32 for character in value)
        ):
            raise ValueError("source URL must be credential-free HTTP(S)")
        host = parsed.hostname.rstrip(".")
        if host.casefold() == "localhost" or host.casefold().endswith((".localhost", ".local")):
            raise ValueError("source URL resolves to a non-public address")
        try:
            literal = ipaddress.ip_address(host)
        except ValueError:
            literal = None
        if literal is not None:
            if not literal.is_global:
                raise ValueError("source URL resolves to a non-public address")
            return value
        try:
            addresses = {ipaddress.ip_address(address) for address in self.resolver(host, port or (443 if parsed.scheme == "https" else 80))}
        except OSError as exc:
            raise ValueError("source host could not be resolved") from exc
        except ValueError as exc:
            raise ValueError("source host resolution returned an invalid address") from exc
        if not addresses:
            raise ValueError("source host could not be resolved")
        if any(not address.is_global for address in addresses):
            raise ValueError("source URL resolves to a non-public address")
        return value

    def _validated_request_target(
        self, value: str
    ) -> tuple[str, dict[str, str], dict[str, bytes]]:
        """Validate once, then connect to that exact public address.

        httpx would otherwise resolve the hostname again after validation,
        leaving a DNS-rebinding window. Tests using an injected transport keep
        the logical URL because no real network resolution occurs there.
        """
        self._validate_url(value)
        if self.transport is not None:
            return value, {}, {}
        parsed = urlsplit(value)
        host = parsed.hostname or ""
        try:
            literal = ipaddress.ip_address(host.rstrip("."))
        except ValueError:
            addresses = sorted(
                {
                    ipaddress.ip_address(address)
                    for address in self.resolver(
                        host, parsed.port or (443 if parsed.scheme == "https" else 80)
                    )
                },
                key=lambda address: (address.version, str(address)),
            )
            if not addresses or any(not address.is_global for address in addresses):
                raise ValueError("source URL resolves to a non-public address")
            literal = addresses[0]
        address = f"[{literal}]" if literal.version == 6 else str(literal)
        port = f":{parsed.port}" if parsed.port is not None else ""
        connect_url = urlunsplit(
            (parsed.scheme, f"{address}{port}", parsed.path, parsed.query, parsed.fragment)
        )
        try:
            requested_literal = ipaddress.ip_address(host.rstrip("."))
        except ValueError:
            requested_literal = None
        header_host = f"[{host}]" if requested_literal is not None and requested_literal.version == 6 else host
        host_header = header_host if parsed.port is None else f"{header_host}:{parsed.port}"
        extensions = {"sni_hostname": host.encode("idna")} if parsed.scheme == "https" else {}
        return connect_url, {"Host": host_header}, extensions

    @staticmethod
    def _system_resolver(host: str, port: int) -> Iterable[str]:
        return {item[4][0] for item in socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)}

    @staticmethod
    def _is_textual_media_type(media_type: str) -> bool:
        return (
            media_type.startswith("text/")
            or media_type in _TEXTUAL_MEDIA_TYPES
            or media_type.endswith("+json")
            or media_type.endswith("+xml")
        )
