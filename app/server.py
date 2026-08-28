"""Minimal HTTP service used to demonstrate a DevOps delivery workflow.

The application intentionally uses only Python's standard library so that the
assessment focuses on delivery engineering rather than application complexity.
"""
from __future__ import annotations

import json
import os
import threading
from collections import Counter
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

SERVICE_NAME = "saas-devops-demo"
DEFAULT_VERSION = "1.0.0"
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8080"))
VERSION = os.getenv("APP_VERSION", DEFAULT_VERSION)

_REQUESTS: Counter[str] = Counter()
_LOCK = threading.Lock()


def _json_bytes(payload: dict[str, Any]) -> bytes:
    return json.dumps(payload, sort_keys=True).encode("utf-8")


def route(path: str) -> tuple[int, str, bytes]:
    """Return status, content type and response body for an HTTP path."""
    with _LOCK:
        _REQUESTS[path] += 1

    if path == "/":
        body = _json_bytes(
            {
                "service": SERVICE_NAME,
                "status": "running",
                "version": VERSION,
            }
        )
        return HTTPStatus.OK, "application/json", body

    if path == "/health":
        body = _json_bytes(
            {
                "service": SERVICE_NAME,
                "status": "healthy",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        )
        return HTTPStatus.OK, "application/json", body

    if path == "/version":
        body = _json_bytes({"service": SERVICE_NAME, "version": VERSION})
        return HTTPStatus.OK, "application/json", body

    if path == "/ready":
        body = _json_bytes(
            {
                "service": SERVICE_NAME,
                "status": "ready",
                "version": VERSION,
            }
        )
        return HTTPStatus.OK, "application/json", body

    if path == "/metrics":
        with _LOCK:
            total = sum(_REQUESTS.values())
            lines = [
                "# HELP saas_http_requests_total Total HTTP requests served.",
                "# TYPE saas_http_requests_total counter",
                f"saas_http_requests_total {total}",
            ]
            for request_path, count in sorted(_REQUESTS.items()):
                safe_path = request_path.replace('"', "")
                lines.append(
                    f'saas_http_requests_by_path_total{{path="{safe_path}"}} {count}'
                )
        return HTTPStatus.OK, "text/plain; version=0.0.4", ("\n".join(lines) + "\n").encode()

    return (
        HTTPStatus.NOT_FOUND,
        "application/json",
        _json_bytes({"error": "not_found", "path": path}),
    )


class RequestHandler(BaseHTTPRequestHandler):
    """HTTP handler exposing the demonstration routes."""

    server_version = "SaaSDevOpsDemo/1.0"

    def do_GET(self) -> None:  # noqa: N802 - inherited API name
        status, content_type, body = route(self.path.split("?", 1)[0])
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        # Structured access logs are preferable in production. Suppress the
        # default stderr log for this small demonstration service.
        return


def serve(host: str = HOST, port: int = PORT) -> None:
    """Run the service until interrupted."""
    server = ThreadingHTTPServer((host, port), RequestHandler)
    print(f"{SERVICE_NAME} {VERSION} listening on {host}:{port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    serve()
