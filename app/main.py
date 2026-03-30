from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.openapi.utils import get_openapi
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from pydantic import BaseModel, ConfigDict

from app.database import Base, engine, get_db
from app.models import User, Item

# Buat tabel database secara otomatis
Base.metadata.create_all(bind=engine)

# Konfigurasi FastAPI dengan OpenAPI/Swagger
app = FastAPI(
    title="Tugas Microservice API",
    description="API untuk manajemen user dan item dengan autentikasi dan RBAC",
    version="1.0.0",
    docs_url="/docs",  # Swagger UI
    redoc_url="/redoc",  # ReDoc documentation
    openapi_url="/openapi.json"  # OpenAPI schema
)

# --- Skema Pydantic (Validasi Data) ---
class UserCreate(BaseModel):
    username: str
    password: str
    role: str = "user"
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "username": "john_doe",
                "password": "secure_password123",
                "role": "user"
            }
        }
    )

class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    
    # 2. Ganti class Config: menjadi model_config
    model_config = ConfigDict(from_attributes=True)

class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Laptop",
                "description": "High performance laptop",
                "price": 1500.00
            }
        }
    )

class ItemResponse(ItemBase):
    id: int
    
    # 3. Ganti class Config: menjadi model_config
    model_config = ConfigDict(from_attributes=True)

# --- Setup Autentikasi Dummy ---
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    # Catatan: Di produksi nyata, Anda harus men-decode token JWT di sini!
    user = db.query(User).filter(User.username == token).first()
    if not user:
        raise HTTPException(status_code=401, detail="Token tidak valid atau kedaluwarsa")
    return user

def get_current_admin(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Access Denied: Hanya admin yang diizinkan")
    return current_user

# --- 1. Endpoint Autentikasi (Register/Login) ---
@app.post(
    "/auth/register", 
    response_model=UserResponse, 
    status_code=201,
    tags=["Authentication"],
    summary="Register user baru",
    description="Membuat akun user baru dengan username, password, dan role (default: 'user')"
)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    # Catatan: Di produksi nyata, password wajib di-hash!
    new_user = User(username=user.username, hashed_password=user.password, role=user.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post(
    "/auth/login",
    tags=["Authentication"],
    summary="Login user",
    description="Melakukan login dan mendapatkan access token"
)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or user.hashed_password != form_data.password:
        raise HTTPException(status_code=401, detail="Username atau password salah")
    
    # Memberikan username sebagai "token" agar pytest dari conftest.py bisa berjalan
    return {"access_token": user.username, "token_type": "bearer"}

# --- 2. Endpoint CRUD Operasional ---
@app.post(
    "/items/", 
    response_model=ItemResponse, 
    status_code=201,
    tags=["Items"],
    summary="Buat item baru",
    description="Membuat item baru (memerlukan autentikasi)"
)
def create_item(item: ItemBase, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    new_item = Item(**item.model_dump()) # Gunakan .dict() jika masih memakai Pydantic v1
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@app.get(
    "/items/", 
    response_model=List[ItemResponse],
    tags=["Items"],
    summary="Dapatkan semua items",
    description="Mengambil daftar semua items (memerlukan autentikasi)"
)
def read_items(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Item).all()

@app.get(
    "/items/{item_id}", 
    response_model=ItemResponse,
    tags=["Items"],
    summary="Dapatkan item berdasarkan ID",
    description="Mengambil detail item dengan ID tertentu (memerlukan autentikasi)"
)
def read_item(item_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item

@app.put(
    "/items/{item_id}", 
    response_model=ItemResponse,
    tags=["Items"],
    summary="Update item",
    description="Mengubah data item (memerlukan autentikasi)"
)
def update_item(item_id: int, item: ItemBase, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    for key, value in item.model_dump().items():
        setattr(db_item, key, value)
        
    db.commit()
    db.refresh(db_item)
    return db_item

@app.delete(
    "/items/{item_id}",
    tags=["Items"],
    summary="Hapus item",
    description="Menghapus item dengan ID tertentu (memerlukan autentikasi)"
)
def delete_item(item_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    db.delete(db_item)
    db.commit()
    return {"detail": "Item berhasil dihapus"}

# --- 3. Pengujian RBAC (Access Denied) ---
@app.delete("/admin/system-logs")
def delete_system_logs(current_admin: User = Depends(get_current_admin)):
    # Endpoint ini menggunakan Depends(get_current_admin)
    # Jika role user biasa, fungsi dependency otomatis melempar HTTP 403 Forbidden
    return {"detail": "System logs berhasil dibersihkan"}