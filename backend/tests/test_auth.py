from fastapi.testclient import TestClient
from project.main import app

client = TestClient(app)


def test_login_fail():

    response = client.post(
        "/login",
        json={
            "email": "fake@gmail.com",
            "password": "wrongpassword"
        }
    )

    data = response.json()

    assert response.status_code == 200
    assert data["success"] == False


    
def test_password_too_short():

    response = client.post(
        "/register",
        json={
            "email": "test@gmail.com",
            "password": "kort"
        }
    )

    data = response.json()

    assert response.status_code == 200
    assert data["success"] == False
    assert data["message"] == "Wachtwoord moet minimaal 12 tekens lang zijn"