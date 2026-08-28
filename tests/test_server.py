from __future__ import annotations

import json
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pytest

from app.server import RequestHandler, route


def decode_json(body: bytes) -> dict[str, object]:
    return json.loads(body.decode("utf-8"))


def test_root_route() -> None:
    status, content_type, body = route("/")
    payload = decode_json(body)
    assert status == 200
    assert content_type == "application/json"
    assert payload["service"] == "saas-devops-demo"
    assert payload["status"] == "running"


def test_health_route() -> None:
    status, _, body = route("/health")
    payload = decode_json(body)
    assert status == 200
    assert payload["status"] == "healthy"
    assert "timestamp" in payload


def test_version_route() -> None:
    status, _, body = route("/version")
    payload = decode_json(body)
    assert status == 200
    assert payload["version"]


def test_metrics_route() -> None:
    route("/health")
    status, content_type, body = route("/metrics")
    text = body.decode("utf-8")
    assert status == 200
    assert content_type.startswith("text/plain")
    assert "saas_http_requests_total" in text
    assert 'path="/health"' in text


def test_unknown_route() -> None:
    status, _, body = route("/missing")
    payload = decode_json(body)
    assert status == 404
    assert payload == {"error": "not_found", "path": "/missing"}


@pytest.fixture()
def live_server() -> str:
    server = ThreadingHTTPServer(("127.0.0.1", 0), RequestHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address
    try:
        yield f"http://{host}:{port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


def test_live_health_endpoint(live_server: str) -> None:
    with urllib.request.urlopen(f"{live_server}/health", timeout=2) as response:
        assert response.status == 200
        payload = json.loads(response.read().decode("utf-8"))
        assert payload["status"] == "healthy"


def test_live_404(live_server: str) -> None:
    with pytest.raises(urllib.error.HTTPError) as exc_info:
        urllib.request.urlopen(f"{live_server}/does-not-exist", timeout=2)
    assert exc_info.value.code == 404


def test_readiness_route() -> None:
    status, _, body = route("/ready")
    payload = decode_json(body)
    assert status == 200
    assert payload["status"] == "ready"
    assert payload["version"]
