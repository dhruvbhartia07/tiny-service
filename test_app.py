import io
import json
import unittest
from http import HTTPStatus
from unittest.mock import Mock, patch

from app import Handler


class HandlerTests(unittest.TestCase):
    def assert_get_response(self, path, expected_status, expected_payload):
        connection = Mock()
        connection.makefile.return_value = io.BytesIO(
            f"GET {path} HTTP/1.0\r\n\r\n".encode("ascii")
        )
        with patch.object(Handler, "log_message"):
            Handler(connection, ("127.0.0.1", 12345), None)

        response = b"".join(call.args[0] for call in connection.sendall.call_args_list)
        head, body = response.split(b"\r\n\r\n", 1)
        status_line, *header_lines = head.decode("ascii").split("\r\n")
        headers = dict(line.split(": ", 1) for line in header_lines)

        self.assertEqual(int(status_line.split(" ", 2)[1]), expected_status)
        self.assertEqual(headers["Content-Type"], "application/json")
        self.assertEqual(int(headers["Content-Length"]), len(body))
        self.assertEqual(json.loads(body), expected_payload)

    def test_health(self):
        self.assert_get_response("/health", HTTPStatus.OK, {"status": "ok"})

    def test_hello(self):
        self.assert_get_response("/hello", HTTPStatus.OK, {"message": "Hello!"})

    def test_query_string_does_not_affect_routing(self):
        self.assert_get_response("/hello?name=Sam", HTTPStatus.OK, {"message": "Hello!"})

    def test_unknown_path(self):
        self.assert_get_response(
            "/missing", HTTPStatus.NOT_FOUND, {"error": "not found"}
        )
