"""Allowlisted runtime bundles; imports never activate or overwrite versions."""
import json
from pathlib import Path, PurePosixPath

from .authority import import_authority
from .contracts import Scope, SetupError, Skill, identifier
from .skills import save_skill
from .storage import Store, digest, encode


RUNTIME_AREAS = {"authority", "skills", "validation-receipts"}
RESEARCH_AREAS = RUNTIME_AREAS | {"patterns", "proposals", "corpora", "cases", "private-keys", "private-results", "private-gates"}


def export_bundle(store: Store, scope: Scope, output: Path, profile: str = "runtime") -> dict:
    if profile not in {"runtime", "research"} or output.exists():
        raise SetupError("use a new export directory and explicit runtime/research profile")
    if any(p.is_symlink() for p in (output, *output.parents)):
        raise SetupError("export path cannot contain symlinks")
    areas = RUNTIME_AREAS if profile == "runtime" else RESEARCH_AREAS
    records = [(area, r) for area in sorted(areas) for r in store.list(scope, area)]
    # PURPOSE and proposal IDs belong to maintenance history, not the runtime.
    if profile == "runtime":
        records = [(area, {**r, "purpose": "Runtime export. Maintenance history excluded.", "proposal_id": None}
                    if area == "skills" else r) for area, r in records]
    output.mkdir(parents=True)
    files = {}
    for area, record in records:
        name = f"{area}/{identifier(record['id'])}.json"
        path = output / name
        path.parent.mkdir(exist_ok=True)
        data = encode(record)
        path.write_bytes(data)
        files[name] = digest(data)
    manifest = {"schema_version": 1, **scope.model_dump(), "profile": profile, "package_version": "0.1.0",
                "files": files, "auto_activate": False}
    (output / "manifest.json").write_bytes(encode(manifest))
    return {"manifest": str(output / "manifest.json"), "hash": digest(manifest), "files": len(files), "profile": profile}


def import_bundle(store: Store, manifest_path: Path, workspace: str) -> dict:
    if manifest_path.is_symlink() or any(p.is_symlink() for p in manifest_path.parents):
        raise SetupError("bundle symlinks are forbidden")
    manifest = json.loads(manifest_path.read_bytes())
    if set(manifest) != {"schema_version", "workspace_id", "workflow_id", "profile", "package_version", "files", "auto_activate"} or manifest["schema_version"] != 1 or manifest["package_version"] != "0.1.0" or manifest["auto_activate"] is not False:
        raise SetupError("incompatible bundle manifest")
    if manifest["profile"] not in {"runtime", "research"}:
        raise SetupError("unknown bundle profile")
    scope = Scope(workspace_id=workspace, workflow_id=manifest["workflow_id"])
    allowed = RUNTIME_AREAS if manifest["profile"] == "runtime" else RESEARCH_AREAS
    values = []
    for name, sha in manifest["files"].items():
        parts = PurePosixPath(name).parts
        if len(parts) != 2 or parts[0] not in allowed or "\\" in name or not parts[1].endswith(".json"):
            raise SetupError("bundle contains a forbidden path/area")
        identifier(parts[1])
        path = manifest_path.parent / name
        if any(p.is_symlink() for p in (path, *path.parents)) or not path.resolve().is_relative_to(manifest_path.parent.resolve()):
            raise SetupError("bundle path escape")
        data = path.read_bytes()
        if digest(data) != sha:
            raise SetupError("bundle file hash mismatch")
        record = json.loads(data)
        if record.get("schema_version") != 1 or record.get("workflow_id") != scope.workflow_id or record.get("workspace_id") != manifest["workspace_id"] or record["id"] != parts[1][:-5]:
            raise SetupError("bundle record scope/identity mismatch")
        values.append((parts[0], {**record, "workspace_id": workspace}))
    # Validate the complete bundle before making any durable destination changes.
    import tempfile
    with tempfile.TemporaryDirectory(prefix="reasoning-import-check-") as tmp:
        # macOS exposes its system temp directory through /var -> /private/var.
        # Resolve our own temporary directory; imported paths still reject symlinks.
        scratch = Store(Path(tmp).resolve())
        _import_records(scratch, scope, values)
    for area, record in values:
        path = store.path(scope, area, record["id"] + ".json")
        if path.exists() and path.read_bytes() != encode(record):
            raise SetupError("bundle would overwrite an immutable record")
    _import_records(store, scope, values)
    return {"status": "imported", "scope": scope.model_dump(), "records": len(values), "activated": False}


def _import_records(store, scope, values):
    sources = [r for a, r in values if a == "authority"]
    import_authority(store, scope, {"schema_version": 1, "authorities": sources})
    for area, record in values:
        if area == "authority":
            continue
        if area == "skills":
            skill = Skill.model_validate(record)
            if not set(skill.source_versions) <= {s["id"] for s in sources}:
                raise SetupError("runtime skill source dependency is absent")
            save_skill(store, scope, skill)
        else:
            store.put(scope, area, record["id"], record)
