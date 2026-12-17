import json
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen


class ApiTests(unittest.TestCase):
    def test_routes(self):
        for path, expected in (
            ("/", {"message": "Bonjour MelkoLab !"}),
            ("/healthz", {"status": "ok"}),
            ("/readyz", {"status": "ok"}),
        ):
            with self.subTest(path=path):
                with urlopen("http://127.0.0.1:8080" + path, timeout=3) as response:
                    self.assertEqual(response.status, 200)
                    self.assertEqual(response.headers.get_content_type(), "application/json")
                    self.assertEqual(json.load(response), expected)

    def test_unknown_route(self):
        with self.assertRaises(HTTPError) as error:
            urlopen("http://127.0.0.1:8080/missing", timeout=3)
        self.assertEqual(error.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
