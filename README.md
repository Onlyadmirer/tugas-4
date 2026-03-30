# Tugas Microservice API

API Microservice untuk manajemen user dan item dengan autentikasi, Role-Based Access Control (RBAC), dan dokumentasi Swagger interaktif.

## 📋 Fitur Utama

- ✅ **Authentication** - Register dan Login user
- ✅ **CRUD Operations** - Create, Read, Update, Delete items
- ✅ **RBAC (Role-Based Access Control)** - Sistem role admin dan user
- ✅ **Swagger/OpenAPI** - Dokumentasi API interaktif
- ✅ **SQLAlchemy ORM** - Database management dengan SQLite
- ✅ **Unit Testing** - Comprehensive test suite dengan pytest
- ✅ **Pydantic** - Input validation dan data serialization

---

## 🗂️ Struktur Project

```
tugas-4/
├── app/
│   ├── __init__.py          # Package initializer
│   ├── main.py              # FastAPI application & endpoints
│   ├── models.py            # SQLAlchemy models (User, Item)
│   ├── database.py          # Database configuration
│   └── __pycache__/         # Cache files
├── test_auth.py             # Authentication tests
├── test_crud.py             # CRUD operations tests
├── test_rbac.py             # RBAC tests
├── conftest.py              # Pytest configuration
├── app.db                   # SQLite database file
└── README.md                # This file
```

---

## 📦 Requirements

- Python 3.8+
- FastAPI 0.135.1
- Uvicorn 0.41.0
- SQLAlchemy 2.0.48
- Pydantic 2.x

---

## 🚀 Installation & Setup

### 1. Clone atau Extract Project

```bash
cd tugas-4
```

### 2. Buat Virtual Environment (Optional tapi Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Atau install manual:

```bash
pip install fastapi uvicorn sqlalchemy pydantic pytest
```

---

## ▶️ Menjalankan Aplikasi

### Cara 1: Menggunakan Uvicorn (Recommended)

```bash
cd d:\Coding\sem-4\tugas-4
uvicorn app.main:app --reload
```

### Cara 2: Menggunakan Python Module

```bash
python -m uvicorn app.main:app --reload
```

### Custom Port dan Host

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**Keluaran yang diharapkan:**

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [...]
INFO:     Started server process [...]
```

---

## 📚 API Documentation

### Akses Dokumentasi

Setelah server berjalan, akses:

- **Swagger UI (Interactive)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc (Alternative)**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **OpenAPI Schema**: [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json)

---

## 🔐 Authentication Flow

### 1. Register User

**Endpoint:** `POST /auth/register`

**Request Body:**

```json
{
  "username": "john_doe",
  "password": "secure_password123",
  "role": "user"
}
```

**Response (201):**

```json
{
  "id": 1,
  "username": "john_doe",
  "role": "user"
}
```

### 2. Login

**Endpoint:** `POST /auth/login`

**Request Body:**

```json
{
  "username": "john_doe",
  "password": "secure_password123"
}
```

**Response:**

```json
{
  "access_token": "john_doe",
  "token_type": "bearer"
}
```

### 3. Menggunakan Token

Copy nilai `access_token` dan gunakan di Swagger:

1. Klik tombol **"Authorize"** ⚠️ (lock icon)
2. Paste token pada field Bearer
3. Klik **"Authorize"**

---

## 📦 API Endpoints

### Items Management

| Method | Endpoint           | Description          | Auth Required |
| ------ | ------------------ | -------------------- | ------------- |
| POST   | `/items/`          | Buat item baru       | ✅ Yes        |
| GET    | `/items/`          | Dapatkan semua items | ✅ Yes        |
| GET    | `/items/{item_id}` | Dapatkan item by ID  | ✅ Yes        |
| PUT    | `/items/{item_id}` | Update item          | ✅ Yes        |
| DELETE | `/items/{item_id}` | Hapus item           | ✅ Yes        |

### Contoh Request (di Swagger atau Postman)

**Create Item:**

```bash
POST /items/
Authorization: Bearer john_doe

{
  "name": "Laptop",
  "description": "High performance laptop",
  "price": 1500.00
}
```

**Response:**

```json
{
  "id": 1,
  "name": "Laptop",
  "description": "High performance laptop",
  "price": 1500.0
}
```

---

## 🧪 Running Tests

### Jalankan Semua Tests

```bash
python -m pytest -v
```

### Jalankan Test Spesifik

```bash
# Authentication tests
python -m pytest test_auth.py -v

# CRUD tests
python -m pytest test_crud.py -v

# RBAC tests
python -m pytest test_rbac.py -v
```

### Expected Output

```
============================= test session starts =============================
platform win32 -- Python 3.13.0, pytest-9.0.2, pluggy-1.6.0

test_auth.py::test_register_user_success PASSED                          [  9%]
test_auth.py::test_register_duplicate_user PASSED                        [ 18%]
test_auth.py::test_login_success PASSED                                  [ 27%]
test_auth.py::test_login_invalid_credentials PASSED                      [ 36%]
test_crud.py::test_create_item PASSED                                    [ 45%]
test_crud.py::test_read_items PASSED                                    [ 54%]
test_crud.py::test_update_item PASSED                                    [ 63%]
test_crud.py::test_delete_item PASSED                                    [ 72%]
test_rbac.py::test_admin_only_endpoint_success PASSED                    [ 81%]
test_rbac.py::test_admin_only_endpoint_access_denied PASSED              [ 90%]
test_rbac.py::test_unauthenticated_access_denied PASSED                  [100%]

============================== 11 passed in 0.34s ===============================
```

---

## 📝 Code Structure

### app/models.py

Database models menggunakan SQLAlchemy:

```python
class User(Base):
    __tablename__ = "users"
    id: int (Primary Key)
    username: str (Unique)
    hashed_password: str
    role: str (default: "user")

class Item(Base):
    __tablename__ = "items"
    id: int (Primary Key)
    name: str
    description: Optional[str]
    price: float
```

### app/main.py

Endpoint routes dan business logic:

- Authentication endpoints (`/auth/register`, `/auth/login`)
- CRUD endpoints (`/items/`, `/items/{item_id}`)
- Security functions (OAuth2 token validation)
- RBAC helper functions

### app/database.py

Database configuration:

- SQLite connection setup
- Session management
- Dependency injection untuk database session

---

## 🔒 Security Notes

⚠️ **Catatan Penting untuk Production:**

1. **Password Hashing**: Gunakan `bcrypt` atau `argon2` untuk hash password
2. **JWT Token**: Implementasikan proper JWT token generation dan validation
3. **HTTPS**: Selalu gunakan HTTPS di production
4. **Environment Variables**: Simpan database URL dan secret keys di `.env` file
5. **CORS**: Configure CORS jika API diakses dari domain berbeda

Contoh untuk production-ready password hashing:

```bash
pip install python-jose[cryptography] passlib[bcrypt]
```

---

## 🛠️ Troubleshooting

### Error: "Module not found"

**Solution:**

```bash
pip install -r requirements.txt
```

### Error: "Port 8000 already in use"

**Solution:**

```bash
uvicorn app.main:app --port 8001 --reload
```

### Database error

**Solution:** Delete `app.db` dan restart:

```bash
rm app.db
uvicorn app.main:app --reload
```

---

## 📖 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Uvicorn Documentation](https://www.uvicorn.org/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [pytest Documentation](https://docs.pytest.org/)

---

## 👤 Author

Created for Tugas Microservice - Semester 4

---

## 📄 License

This project is open source and available under the MIT License.

---

## 💡 Tips

- ✅ Gunakan Swagger UI (`/docs`) untuk test API secara interaktif
- ✅ Baca response schema untuk memahami format respons
- ✅ Jalankan tests sebelum deploy
- ✅ Gunakan `--reload` saat development untuk auto-restart
- ✅ Simpan credentials dengan aman di environment variables
