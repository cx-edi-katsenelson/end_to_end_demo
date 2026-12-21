import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_health_get(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_health_rejects_post(client):
    assert client.post("/").status_code == 405


def test_data_post_evaluates_expression(client):
    resp = client.post("/data", json={"expression": "1 + 2"})
    assert resp.status_code == 200
    assert resp.get_json() == {"result": "3"}


def test_data_rejects_get(client):
    assert client.get("/data").status_code == 405


def test_data_missing_expression(client):
    assert client.post("/data", json={"foo": "bar"}).status_code == 400


def test_data_invalid_json(client):
    resp = client.post("/data", data="not json", content_type="text/plain")
    assert resp.status_code == 400
