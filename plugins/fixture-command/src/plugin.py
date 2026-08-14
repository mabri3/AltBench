from __future__ import annotations

import json
import sys


request = json.loads(sys.stdin.readline())
mode = request.get("settings", {}).get("mode", "ok")
if mode == "crash":
    raise RuntimeError("fixture crash")
if mode == "oversized":
    sys.stdout.write("x" * 1_100_000)
    raise SystemExit(0)
if mode == "invalid":
    print("not json")
    raise SystemExit(0)
if mode == "timeout":
    import time
    time.sleep(60)
payload = request.get("payload", {})
query = payload.get("query", "fixture")
response = {
    "protocol_version": 1,
    "id": request["id"],
    "ok": True,
    "result": {
        "hits": [{
            "title": f"Fixture result for {query}",
            "url": "https://example.test/fixture-authority",
            "snippet": "fixture",
        }],
        "external_calls": 0,
    },
    "metrics": {"tokens": 0, "cost": 0},
}
print(json.dumps(response))
