from __future__ import annotations

import json
import socket
from dataclasses import dataclass
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class TransportFailure(Exception):
    pass


@dataclass(frozen=True)
class Response:
    status: int
    body: Any
    headers: dict[str, str]


class Transport:
    def __init__(self, timeout: float = 15.0) -> None:
        self.timeout = timeout

    def request(self, method: str, url: str, headers: dict[str, str], payload: Any = None) -> Response:
        data = None if payload is None else json.dumps(payload, separators=(",", ":")).encode("utf-8")
        request = Request(url=url, data=data, headers=headers, method=method)
        try:
            with urlopen(request, timeout=self.timeout) as response:
                raw = response.read()
                return Response(response.status, _decode(raw), dict(response.headers.items()))
        except HTTPError as error:
            raw = error.read()
            return Response(error.code, _decode(raw), dict(error.headers.items()))
        except (URLError, TimeoutError, socket.timeout, OSError) as error:
            raise TransportFailure(type(error).__name__) from error


def _decode(raw: bytes) -> Any:
    if not raw:
        return None
    try:
        return json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return {"non_json_response": True}
