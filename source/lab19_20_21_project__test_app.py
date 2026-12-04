import importlib
import pytest

@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DB_PATH", str(tmp_path / "test.db"))
    import app
    importlib.reload(app)
    app.app.config["TESTING"] = True
    return app.app.test_client()

def test_crud(client):
    response = client.post("/tasks", json={"title": "Проверить проект"})
    assert response.status_code == 201
    task_id = response.json["id"]
    assert len(client.get("/tasks").json) == 1
    assert client.put(f"/tasks/{task_id}", json={"done": True}).status_code == 200
    assert client.get("/tasks").json[0]["done"] == 1
    assert client.delete(f"/tasks/{task_id}").status_code == 200
    assert client.get("/tasks").json == []

def test_invalid_and_missing(client):
    assert client.post("/tasks", json={"title": " "}).status_code == 400
    assert client.put("/tasks/1", json={"done": "yes"}).status_code == 400
    assert client.delete("/tasks/1").status_code == 404
