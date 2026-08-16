from __future__ import annotations

import json
import sys

from librarian import handle_request


def main() -> None:
    try:
        request = json.loads(sys.stdin.readline())
    except (json.JSONDecodeError, UnicodeError) as exc:
        response = {
            "protocol_version": 1,
            "id": None,
            "ok": False,
            "error": f"invalid JSON request: {str(exc)[:400]}",
            "metrics": {"tokens": 0, "cost": 0},
        }
    else:
        response = handle_request(request)
    sys.stdout.write(json.dumps(response, ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
