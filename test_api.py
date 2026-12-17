import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_get_notes(client):
    res = client.get("/notes")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)


def test_create_and_fetch_note(client):
    payload = {"text": "CI Test Note"}
    post_res = client.post("/notes", json=payload)
    assert post_res.status_code == 201
    created = post_res.get_json()
    assert created.get("text") == "CI Test Note"
    assert "id" in created

    get_res = client.get("/notes")
    assert get_res.status_code == 200
    texts = [n.get("text") for n in get_res.get_json()]
    assert "CI Test Note" in texts


def test_invalid_payload(client):
    res = client.post("/notes", json={"text": "   "})
    assert res.status_code == 400
    assert "error" in res.get_json()
