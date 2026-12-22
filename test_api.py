from fastapi.testclient import TestClient
from main import app
client = TestClient(app)
def test_contract():
    assert client.get("/health").json() == {"status":"ok"}
    assert client.post("/items",json={"name":"Invalid","price":-1}).status_code == 422
    r = client.post("/items",json={"name":"Test","price":100})
    assert r.status_code == 201
    id=r.json()["id"]
    assert client.get(f"/items/{id}").json()["name"] == "Test"
    assert client.patch(f"/items/{id}",json={"name":"Updated","price":50}).status_code == 200
    assert client.delete(f"/items/{id}").status_code == 204
    assert client.get(f"/items/{id}").status_code == 404
