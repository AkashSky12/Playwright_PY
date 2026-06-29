"""API reference solutions. Run: pip install requests pytest && pytest -v"""
import pytest, requests

BASE = "https://jsonplaceholder.typicode.com"


@pytest.fixture
def session():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s


def test_get_user():
    r = requests.get(f"{BASE}/users/1")
    assert r.status_code == 200
    assert "name" in r.json()

def test_user_list():
    r = requests.get(f"{BASE}/users")
    assert len(r.json()) == 10

def test_not_found():
    assert requests.get(f"{BASE}/users/999").status_code == 404

def test_response_time():
    r = requests.get(f"{BASE}/users")
    assert r.elapsed.total_seconds() < 2

def test_create_post(session):
    r = session.post(f"{BASE}/posts", json={"title": "t", "body": "b", "userId": 1})
    assert r.status_code == 201
    assert r.json()["id"] is not None

def test_schema():
    u = requests.get(f"{BASE}/users/1").json()
    assert isinstance(u["id"], int)
    assert isinstance(u["name"], str)
    assert isinstance(u["address"], dict)
    assert "@" in u["email"]

@pytest.mark.parametrize("uid", [1, 2, 3, 4, 5])
def test_users_exist(uid):
    assert requests.get(f"{BASE}/users/{uid}").status_code == 200

def test_chain(session):
    created = session.post(f"{BASE}/posts", json={"title": "x"}).json()
    assert created["id"]
