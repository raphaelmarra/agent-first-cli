"""Reusable HTTP transport: no endpoint, resource, field, or business-rule literals."""

from __future__ import annotations

import json
import socket
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass


@dataclass(frozen=True)
class Response:
    status: int
    headers: dict[str, str]
    body: bytes

    def json(self):
        return json.loads(self.body.decode("utf-8"))


class TransportFailure(Exception):
    def __init__(self, kind: str, message: str, response: Response | None = None):
        super().__init__(message)
        self.kind = kind
        self.response = response


def request(method: str, url: str, headers: dict[str, str] | None = None,
            form: dict[str, object] | None = None, timeout: float = 10.0) -> Response:
    data = None if form is None else urllib.parse.urlencode(form).encode("utf-8")
    actual_headers = dict(headers or {})
    if form is not None:
        actual_headers.setdefault("Content-Type", "application/x-www-form-urlencoded")
    req = urllib.request.Request(url=url, data=data, headers=actual_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as reply:
            return Response(reply.status, {key.lower(): value for key, value in reply.headers.items()}, reply.read())
    except urllib.error.HTTPError as exc:
        response = Response(exc.code, {key.lower(): value for key, value in exc.headers.items()}, exc.read())
        raise TransportFailure("http", f"HTTP {exc.code}", response) from exc
    except (TimeoutError, socket.timeout) as exc:
        raise TransportFailure("timeout", "request timed out") from exc
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, (TimeoutError, socket.timeout)):
            raise TransportFailure("timeout", "request timed out") from exc
        raise TransportFailure("network", str(exc.reason)) from exc
