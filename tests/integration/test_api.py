import unittest

from fastapi.testclient import TestClient

from app.main import app


class ApiSmokeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_health_endpoint(self) -> None:
        response = self.client.get("/api/v1/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_api_documentation(self) -> None:
        docs_response = self.client.get("/docs")
        schema_response = self.client.get("/openapi.json")

        self.assertEqual(docs_response.status_code, 200)
        self.assertEqual(schema_response.status_code, 200)
        self.assertIn("/api/v1/health", schema_response.json()["paths"])


if __name__ == "__main__":
    unittest.main()
