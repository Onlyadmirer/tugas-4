# conftest.py (Bagian atas)
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool  # 1. Tambahkan import ini

from app.main import app
from app.database import Base, get_db
from app.models import User, Item 

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

# 2. Tambahkan poolclass=StaticPool di sini
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False},
    poolclass=StaticPool, 
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db_session():
    """Membuat tabel database baru untuk setiap test, lalu menghapusnya."""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(db_session):
    """Dependency override untuk menggunakan database testing."""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
            
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c

@pytest.fixture(scope="function")
def user_token(client):
    """Fixture pembantu untuk mendaftarkan user biasa dan mendapatkan token JWT."""
    client.post("/auth/register", json={
        "username": "user_biasa",
        "password": "password123",
        "role": "user"
    })
    response = client.post("/auth/login", data={
        "username": "user_biasa",
        "password": "password123"
    })
    return response.json()["access_token"]

@pytest.fixture(scope="function")
def admin_token(client):
    """Fixture pembantu untuk mendaftarkan admin dan mendapatkan token JWT."""
    client.post("/auth/register", json={
        "username": "admin_user",
        "password": "adminpassword",
        "role": "admin"
    })
    response = client.post("/auth/login", data={
        "username": "admin_user",
        "password": "adminpassword"
    })
    return response.json()["access_token"]