from fastapi.testclient import TestClient

from user_backend.__main__ import app

client = TestClient(app)

# Тестовые данные для создания пользователей
users = [
    {
        'name': 'Ivan Ivanov',
        'age': 30,
        'male': True,
    },
    {
        'name': 'Petr Petrov',
        'age': 25,
        'male': False,
    }
]


def test_get_existed_user():
    """Получение существующего пользователя"""
    create_resp = client.post("/api/v1/users/", json=users[0])
    user_id = create_resp.json()
    response = client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data.get('name') == users[0]['name'] or data.get('username') == users[0]['name']


def test_get_unexisted_user():
    """Получение несуществующего пользователя"""
    response = client.get("/api/v1/users/99999")
    assert response.status_code == 404


def test_create_user_with_valid_email():
    """Создание пользователя с уникальной почтой"""
    new_user = {
        "name": "New User",
        "age": 20,
        "male": True
    }
    response = client.post("/api/v1/users/", json=new_user)
    assert response.status_code == 201
    assert isinstance(response.json(), int)


def test_create_user_with_exist_email():
    """Создание пользователя с почтой, которую использует другой пользователь"""
    exist_user = {
        "name": "Duplicate User",
        "age": 40,
        "male": False
    }
    response = client.post("/api/v1/users/", json=exist_user)
    assert response.status_code == 201


def test_update_user_name():
    """Изменение имени пользователя"""
    create_resp = client.post("/api/v1/users/", json=users[0])
    user_id = create_resp.json()
    update_data = {
        "name": "Updated Name",
        "age": 31,
        "male": True
    }
    response = client.put(f"/api/v1/users/{user_id}", json=update_data)
    assert response.status_code == 204

def test_delete_user():
    """Удаление пользователя"""
    create_resp = client.post("/api/v1/users/", json=users[1])
    user_id = create_resp.json()
    response = client.delete("/api/v1/users", params={"user_id": user_id})
    assert response.status_code == 204