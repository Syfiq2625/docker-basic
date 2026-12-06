import pytest

from app.main import create_app


@pytest.fixture()
def client():
    return create_app().test_client()


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_index(client):
    res = client.get("/")
    assert res.status_code == 200
    assert "message" in res.get_json()


def test_greet_default(client):
    assert client.get("/api/greet").get_json()["message"] == "Halo, dunia!"


def test_greet_with_name(client):
    res = client.get("/api/greet?name=Vilora")
    assert res.get_json()["message"] == "Halo, Vilora!"


def test_secret_check_never_leaks_values(client):
    body = client.get("/api/secret-check").get_json()
    assert set(body) == {"api_key_loaded", "db_password_loaded"}
    assert all(isinstance(v, bool) for v in body.values())
