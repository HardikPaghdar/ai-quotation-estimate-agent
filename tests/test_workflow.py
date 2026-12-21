import os
import tempfile
import unittest
from fastapi.testclient import TestClient
from app import app, CONFIG

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["DEMO_DB"] = self.tmp.name+"/test.sqlite3"
        self.client = TestClient(app)

    def tearDown(self):
        os.environ.pop("DEMO_DB", None)
        self.tmp.cleanup()

    def run_demo(self, **overrides):
        res = self.client.post("/api/runs", json=dict(CONFIG["sample"], **overrides))
        self.assertEqual(res.status_code, 201, res.text)
        return res.json()

    def test_health_and_ui(self):
        self.assertEqual(self.client.get("/health").json()["status"], "ok")
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertEqual(self.client.get("/api/config").status_code, 200)

    def test_happy_path_and_history(self):
        r = self.run_demo()
        self.assertEqual(r["status"], 'Draft')
        self.assertIn('Approve estimate', r["actions"])
        response = self.client.post("/api/runs/"+r["id"]+"/action", json={"action":'Approve estimate'})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["status"], 'Approved')
        self.assertEqual(self.client.get("/api/runs").json()[0]["status"], 'Approved')
        self.assertEqual(self.client.post("/api/runs/"+r["id"]+"/action", json={"action":'Approve estimate'}).status_code, 409)

    def test_negative_case(self):
        res = self.client.post("/api/runs", json=dict(CONFIG["sample"], **{'hours': 0}))
        self.assertEqual(res.status_code, 422)
    def test_missing_fields_and_unknown_action(self):
        self.assertEqual(self.client.post("/api/runs", json={}).status_code, 422)
        r = self.run_demo()
        self.assertEqual(self.client.post("/api/runs/"+r["id"]+"/action", json={"action":"not allowed"}).status_code, 409)
        self.assertEqual(self.client.get("/api/runs/not-found/download").status_code, 404)

    def test_total_from_rate_card(self):
        response = self.run_demo()
        self.assertEqual(response["total"], 1420)
        download = self.client.get("/api/runs/"+response["id"]+"/download")
        self.assertEqual(download.headers["content-type"], "application/pdf")
        self.assertTrue(download.content.startswith(b"%PDF"))
