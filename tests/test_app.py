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


def test_data_post_evaluates_literal(client):
    resp = client.post("/data", json={"expression": "3"})
    assert resp.status_code == 200
    assert resp.get_json() == {"result": "3"}


def test_data_post_evaluates_literal_container(client):
    resp = client.post("/data", json={"expression": "[1, 2, {'a': 3}]"})
    assert resp.status_code == 200
    assert resp.get_json() == {"result": "[1, 2, {'a': 3}]"}


@pytest.mark.parametrize(
    "expression",
    [
        "__import__('os').system('id')",
        "__import__('os').getcwd()",
        "open('/etc/passwd').read()",
        "().__class__.__bases__",
        "1 + 2",
        "",
    ],
)
def test_data_rejects_code_execution(client, expression):
    resp = client.post("/data", json={"expression": expression})
    assert resp.status_code == 400


def test_data_rejects_non_string_expression(client):
    assert client.post("/data", json={"expression": 5}).status_code == 400


def test_data_rejects_get(client):
    assert client.get("/data").status_code == 405


def test_data_missing_expression(client):
    assert client.post("/data", json={"foo": "bar"}).status_code == 400


def test_data_invalid_json(client):
    resp = client.post("/data", data="not json", content_type="text/plain")
    assert resp.status_code == 400
