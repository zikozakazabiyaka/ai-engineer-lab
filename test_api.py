from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chunk_basic():
    response = client.post(
        "/chunk",
        json={"text": "abcdefghij", "chunk_size": 4, "overlap": 0},
    )
    assert response.status_code == 200
    assert response.json() == {"count": 3, "chunks": ["abcd", "efgh", "ij"]}


def test_chunk_uses_defaults():
    response = client.post("/chunk", json={"text": "short text"})
    assert response.status_code == 200
    assert response.json() == {"count": 1, "chunks": ["short text"]}


def test_chunk_overlap_too_big():
    response = client.post(
        "/chunk",
        json={"text": "abcdefghij", "chunk_size": 4, "overlap": 4},
    )
    assert response.status_code == 422
    assert "overlap" in response.json()["detail"]


def test_chunk_missing_text():
    response = client.post("/chunk", json={"chunk_size": 4})
    assert response.status_code == 422


def test_chunk_negative_overlap():
    response = client.post(
        "/chunk",
        json={"text": "abc", "chunk_size": 4, "overlap": -1},
    )
    assert response.status_code == 422
