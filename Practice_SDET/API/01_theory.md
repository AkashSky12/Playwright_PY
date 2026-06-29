# API Testing — Theory (read once, 30 min)

API testing is the highest value-per-hour skill. No browser, fast, stable. Uses `requests` + pytest.

## Setup
```bash
pip install requests pytest
```
Practice API: https://reqres.in and https://jsonplaceholder.typicode.com

## 1. HTTP basics you MUST know
| Method | Use | Success code |
|--------|-----|-------------|
| GET | read | 200 |
| POST | create | 201 |
| PUT/PATCH | update | 200 |
| DELETE | remove | 200/204 |
Errors: 400 bad request, 401 unauth, 403 forbidden, 404 not found, 500 server error.

## 2. First request
```python
import requests
r = requests.get("https://jsonplaceholder.typicode.com/users/1")
assert r.status_code == 200
data = r.json()                # dict
assert data["id"] == 1
```

## 3. POST with body
```python
r = requests.post("https://reqres.in/api/users",
                  json={"name": "Akash", "job": "SDET"})
assert r.status_code == 201
assert r.json()["name"] == "Akash"
```

## 4. Headers, params, auth
```python
requests.get(url, params={"page": 2})
requests.get(url, headers={"Authorization": "Bearer TOKEN"})
```

## 5. What to validate in EVERY API test
1. **Status code** — `r.status_code == 200`
2. **Body fields** — `data["email"] == "x@y.com"`
3. **Response time** — `r.elapsed.total_seconds() < 2`
4. **Schema** — keys exist & correct types
5. **Headers** — `r.headers["Content-Type"]`

## 6. Pytest structure
```python
import pytest, requests
BASE = "https://jsonplaceholder.typicode.com"

def test_get_user():
    r = requests.get(f"{BASE}/users/1")
    assert r.status_code == 200
    assert "email" in r.json()

@pytest.mark.parametrize("uid", [1,2,3])
def test_users_exist(uid):
    assert requests.get(f"{BASE}/users/{uid}").status_code == 200
```

## 7. Schema validation (light)
```python
def test_schema():
    u = requests.get(f"{BASE}/users/1").json()
    for key in ["id","name","email","phone"]:
        assert key in u
    assert isinstance(u["id"], int)
```

## IGNORE: OAuth flows deep dive, GraphQL, contract testing, Postman/Newman (know name only).

➡️ Now do `02_exercises.md`.
