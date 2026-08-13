from __future__ import annotations

import json
import socket
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any


class TransportFailure(RuntimeError):
    def __init__(self, kind: str, message: str, *, received: Any = None):
        super().__init__(message)
        self.kind = kind
        self.received = received


@dataclass(frozen=True)
class TransportResponse:
    status: int
    body: dict[str, Any]
    headers: dict[str, str]


class UrllibTransport:
    """HTTP adapter with no API-specific decisions."""

    def send(
        self,
        base_url: str,
        invocation: dict[str, Any],
        form: dict[str, Any],
        timeout: float,
    ) -> TransportResponse:
        method = invocation["method"]
        url = base_url.rstrip("/") + invocation["path"]
        encoding = invocation["encoding"]
        if encoding != "form_urlencoded":
            raise TransportFailure("unsupported_encoding", f"unsupported request encoding: {encoding}")
        data = urllib.parse.urlencode(form).encode("utf-8")
        request = urllib.request.Request(
            url,
            data=data,
            method=method,
            headers={"Content-Type": invocation["content_type"]},
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                raw = response.read().decode("utf-8")
                try:
                    body = json.loads(raw)
                except json.JSONDecodeError as exc:
                    raise TransportFailure("invalid_json", "API response is not valid JSON", received=raw[:200]) from exc
                if not isinstance(body, dict):
                    raise TransportFailure("invalid_json", "API response root is not an object")
                return TransportResponse(
                    status=response.status,
                    body=body,
                    headers={key.lower(): value for key, value in response.headers.items()},
                )
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                body = json.loads(raw)
            except json.JSONDecodeError:
                body = {"raw": raw[:200]}
            return TransportResponse(status=exc.code, body=body, headers={})
        except (TimeoutError, socket.timeout) as exc:
            raise TransportFailure("timeout_before_send", str(exc)) from exc
        except urllib.error.URLError as exc:
            raise TransportFailure("connection", str(exc.reason)) from exc
