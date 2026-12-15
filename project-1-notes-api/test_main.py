from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


def setup_function():
    main.notes.clear()
    main.next_id = 1


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_create_and_list_note():
    r = client.post("/notes", json={"text": "hello"})
    assert r.status_code == 201
    assert r.json() == {"id": 1, "text": "hello"}

    r = client.get("/notes")
    assert r.json() == [{"id": 1, "text": "hello"}]


def test_delete_note():
    client.post("/notes", json={"text": "temp"})
    assert client.delete("/notes/1").status_code == 204
    assert client.get("/notes").json() == []


def test_delete_missing_note_returns_404():
    assert client.delete("/notes/99").status_code == 404


def test_empty_text_is_rejected():
    r = client.post("/notes", json={"text": ""})
    assert r.status_code == 422