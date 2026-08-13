import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class TransportFailure(Exception):
    def __init__(self, message, after_send=False):
        super().__init__(message)
        self.after_send = after_send


class FormTransport:
    def __init__(self, base_url, timeout=2.0):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def call(self, invocation, form):
        url = self.base_url + invocation["path"]
        data = urlencode(form).encode("utf-8")
        request = Request(url, data=data, method=invocation["method"])
        request.add_header("Content-Type", invocation["content_type"])
        try:
            with urlopen(request, timeout=self.timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            raise TransportFailure(f"HTTP {exc.code}", after_send=True) from exc
        except (URLError, TimeoutError, ConnectionError, json.JSONDecodeError) as exc:
            raise TransportFailure(str(exc), after_send=True) from exc
