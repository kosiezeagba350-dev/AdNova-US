from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health():
    r=client.get("/health")
    assert r.status_code==200
    assert r.json()["status"]=="ok"

def test_registration_and_dashboard():
    import uuid
    email=f"{uuid.uuid4().hex}@example.test"
    r=client.post("/auth/register",json={"full_name":"Test User","email":email,"password":"correct-horse-battery","workspace_name":"Test"})
    assert r.status_code==200
    token=r.json()["access_token"]
    h={"Authorization":f"Bearer {token}"}
    assert client.get("/dashboard",headers=h).status_code==200
    assert client.post("/leads",headers=h,json={"name":"Lead One","company":"Example"}).status_code==200
    assert len(client.get("/leads",headers=h).json())==1
