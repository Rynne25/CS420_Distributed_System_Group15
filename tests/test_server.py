import unittest
import threading
import json
import sys
import os
from urllib.request import urlopen
from urllib.error import HTTPError

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../app")))

from server import HTTPServer, DistributedAPIHandler


class SilentHandler(DistributedAPIHandler):
    def log_message(self, format, *args):
        pass  # Tắt log stdout khi chạy test


class TestDistributedServer(unittest.TestCase):
    """Kiểm thử API Endpoint của Server phân tán"""

    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), SilentHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_health_endpoint(self):
        url = f"http://127.0.0.1:{self.port}/health"
        with urlopen(url) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["status"], "HEALTHY")

    def test_chunk_endpoint_prime_count(self):
        url = f"http://127.0.0.1:{self.port}/api/chunk?start=1&end=10&task=prime_count"
        with urlopen(url) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["status"], "SUCCESS")
            self.assertEqual(data["count"], 4)
            self.assertEqual(data["primes"], [2, 3, 5, 7])

    def test_chunk_endpoint_sum(self):
        url = f"http://127.0.0.1:{self.port}/api/chunk?start=1&end=5&task=sum"
        with urlopen(url) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["status"], "SUCCESS")
            self.assertEqual(data["count"], 15)

    def test_chunk_endpoint_invalid_param(self):
        url = f"http://127.0.0.1:{self.port}/api/chunk?start=abc&end=10"
        with self.assertRaises(HTTPError) as ctx:
            urlopen(url)
        self.assertEqual(ctx.exception.code, 400)
        ctx.exception.close()


if __name__ == "__main__":
    unittest.main()
