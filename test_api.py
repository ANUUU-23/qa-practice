import requests

def test_get_users_page_2():
    r = requests.get("https://reqres.in/api/users", params={"page": 2})
    assert r.status_code == 200
    body = r.json()
    assert body["page"] == 2
    assert len(body["data"]) == 6

def test_create_user():
    r = requests.post("https://reqres.in/api/users", json={"name": "anusree", "job": "qa"})
    assert r.status_code == 201
    body = r.json()
    assert body["name"] == "anusree"

def test_user_not_found():
    r = requests.get("https://reqres.in/api/users/23")
    assert r.status_code == 404
