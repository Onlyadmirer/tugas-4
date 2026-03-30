# test_auth.py

def test_register_user_success(client):
    response = client.post(
        "/auth/register",
        json={"username": "testuser", "password": "testpassword", "role": "user"}
    )
    assert response.status_code == 201
    assert response.json()["username"] == "testuser"

def test_register_duplicate_user(client):
    # Buat user pertama
    client.post("/auth/register", json={"username": "testuser", "password": "testpassword", "role": "user"})
    
    # Coba daftar dengan username yang sama
    response = client.post("/auth/register", json={"username": "testuser", "password": "newpassword", "role": "user"})
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"].lower()

def test_login_success(client):
    # Setup user
    client.post("/auth/register", json={"username": "testuser", "password": "testpassword", "role": "user"})
    
    # Login (FastAPI OAuth2PasswordRequestForm menggunakan form-data, bukan JSON)
    response = client.post("/auth/login", data={"username": "testuser", "password": "testpassword"})
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_invalid_credentials(client):
    response = client.post("/auth/login", data={"username": "wronguser", "password": "wrongpassword"})
    assert response.status_code == 401