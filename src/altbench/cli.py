"""One-command local development launcher for AltBench."""

from __future__ import annotations

import argparse
import os
import platform
import signal
import socket
import subprocess
import sys
import time
import webbrowser
from pathlib import Path


def _wait_for_port(host: str, port: int, processes: list[subprocess.Popen[bytes]], timeout: float = 30) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        for process in processes:
            if process.poll() is not None:
                raise RuntimeError(f"A local AltBench process exited early with status {process.returncode}.")
        try:
            with socket.create_connection((host, port), timeout=0.25):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError(f"Timed out waiting for http://{host}:{port}.")


def _port_is_open(host: str, port: int) -> bool:
    try:
        with socket.create_connection((host, port), timeout=0.2):
            return True
    except OSError:
        return False


def _terminate(processes: list[subprocess.Popen[bytes]]) -> None:
    for process in processes:
        if process.poll() is None:
            try:
                os.killpg(process.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
    deadline = time.monotonic() + 5
    for process in processes:
        if process.poll() is None:
            try:
                process.wait(timeout=max(0.1, deadline - time.monotonic()))
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
    for process in processes:
        if process.poll() is None:
            process.wait()


def _npm_command() -> list[str]:
    """Keep Node on the host architecture when `uv` itself runs through Rosetta."""
    if platform.system() == "Darwin":
        probe = subprocess.run(
            ["/usr/sbin/sysctl", "-n", "hw.optional.arm64"],
            text=True,
            capture_output=True,
            check=False,
        )
        if probe.returncode == 0 and probe.stdout.strip() == "1":
            return ["/usr/bin/arch", "-arm64", "npm"]
    return ["npm"]


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "reasoning":
        from .reasoning.cli import main as reasoning_main
        return reasoning_main(argv[1:])
    parser = argparse.ArgumentParser(description="Start the local AltBench API and browser interface.")
    parser.add_argument("--no-browser", action="store_true", help="start both servers without opening a browser")
    parser.add_argument("--web-port", type=int, default=5173, help="loopback Vite port (default: 5173)")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[2]
    processes: list[subprocess.Popen[bytes]] = []
    try:
        for port in (8765, args.web_port):
            if not 1 <= port <= 65535:
                raise RuntimeError(f"Invalid local port: {port}.")
            if _port_is_open("127.0.0.1", port):
                raise RuntimeError(f"Local port {port} is already in use.")
        processes.append(subprocess.Popen([
            sys.executable, "-m", "uvicorn", "altbench.api:app",
            "--host", "127.0.0.1", "--port", "8765",
        ], cwd=root, start_new_session=True))
        processes.append(subprocess.Popen([
            *_npm_command(), "--prefix", "web", "run", "dev", "--",
            "--host", "127.0.0.1", "--port", str(args.web_port), "--strictPort",
        ], cwd=root, start_new_session=True))
        _wait_for_port("127.0.0.1", 8765, processes)
        _wait_for_port("127.0.0.1", args.web_port, processes)
        if not args.no_browser:
            webbrowser.open(f"http://127.0.0.1:{args.web_port}")
        while all(process.poll() is None for process in processes):
            time.sleep(0.25)
        return next((process.returncode or 0 for process in processes if process.poll() is not None), 0)
    except KeyboardInterrupt:
        return 130
    except (OSError, RuntimeError) as exc:
        print(f"AltBench could not start: {exc}", file=sys.stderr)
        return 1
    finally:
        _terminate(processes)


if __name__ == "__main__":
    raise SystemExit(main())
