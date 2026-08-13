from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_root(): assert client.get("/").status_code==200
def test_live(): assert client.get("/health/live").json()["status"]=="alive"
def test_ready(): assert client.get("/health/ready").json()["status"]=="ready"
def test_metrics(): assert "devops_lab_http_requests_total" in client.get("/metrics").text
