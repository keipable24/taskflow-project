import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(tmp_path / "test.sqlite3")
    app.config["TESTING"] = True
    return app.test_client()


def test_index(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"TaskFlow" in response.data


def test_create_and_filter(client):
    response = client.post("/tasks", data={"title": "Belajar", "priority": "high"},
                           follow_redirects=True)
    assert b"Belajar" in response.data
    assert b"Belajar" in client.get("/?status=pending").data
    assert b"Belajar" not in client.get("/?status=completed").data
    client.post("/tasks/1/toggle")
    assert b"Belajar" in client.get("/?status=completed").data
    assert b"Belajar" not in client.get("/?status=pending").data
    client.post("/tasks/1/toggle")
    assert b"Belajar" in client.get("/?status=pending").data


def test_delete(client):
    client.post("/tasks", data={"title": "Hapus"})
    response = client.post("/tasks/1/delete", follow_redirects=True)
    assert "berhasil dihapus".encode() in response.data
    assert b"<h3>Hapus</h3>" not in response.data


@pytest.mark.parametrize("data", [
    {"title": " "}, {"title": "x" * 101}, {"title": "A", "priority": "urgent"}
])
def test_invalid_create(client, data):
    response = client.post("/tasks", data=data, follow_redirects=True)
    assert b'class="error"' in response.data


@pytest.mark.parametrize("action", ["toggle", "delete"])
def test_missing_task(client, action):
    response = client.post(f"/tasks/999/{action}", follow_redirects=True)
    assert "Task tidak ditemukan.".encode() in response.data


def test_invalid_filter(client):
    response = client.get("/?status=unknown")
    assert b'class="error"' in response.data
