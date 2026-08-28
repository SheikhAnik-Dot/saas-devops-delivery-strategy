"""HTTP smoke test used after a candidate deployment."""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8080").rstrip("/")


def main() -> int:
    try:
        with urllib.request.urlopen(f"{BASE_URL}/health", timeout=5) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (OSError, urllib.error.URLError, json.JSONDecodeError) as exc:
        print(f"Smoke test failed: {exc}")
        return 1

    if response.status != 200 or payload.get("status") != "healthy":
        print(f"Smoke test failed: HTTP {response.status}, payload={payload}")
        return 1

    print(f"Smoke test passed for {BASE_URL}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
