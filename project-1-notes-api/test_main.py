import pytest
from fastapi.testclient import TestClient

import db
import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB_PATH", str(tmp_path / "test.db"))
    db.init_db()


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_create_and_list_note():
    r = client.post("/notes", json={"text": "hello"})
    assert r.status_code == 201
    assert r.json() == {"id": 1, "text": "hello"}
    assert client.get("/notes").json() == [{"id": 1, "text": "hello"}]


def test_get_note():
    client.post("/notes", json={"text": "find me"})
    r = client.get("/notes/1")
    assert r.status_code == 200
    assert r.json() == {"id": 1, "text": "find me"}


def test_get_missing_note_returns_404():
    assert client.get("/notes/99").status_code == 404


def test_delete_note():
    client.post("/notes", json={"text": "temp"})
    assert client.delete("/notes/1").status_code == 204
    assert client.get("/notes").json() == []


def test_delete_missing_note_returns_404():
    assert client.delete("/notes/99").status_code == 404


def test_empty_text_is_rejected():
    assert client.post("/notes", json={"text": ""}).status_code == 422


def test_init_db_does_not_wipe_existing_notes():
    client.post("/notes", json={"text": "keep me"})
    db.init_db()
    assert len(client.get("/notes").json()) == 1