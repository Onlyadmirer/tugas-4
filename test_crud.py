# test_crud.py

def test_create_item(client, user_token):
    headers = {"Authorization": f"Bearer {user_token}"}
    response = client.post(
        "/items/",
        json={"name": "Laptop", "description": "Laptop Gaming", "price": 1500},
        headers=headers
    )
    assert response.status_code == 201
    assert response.json()["name"] == "Laptop"

def test_read_items(client, user_token):
    headers = {"Authorization": f"Bearer {user_token}"}
    # Buat dummy item terlebih dahulu
    client.post("/items/", json={"name": "Mouse", "price": 50}, headers=headers)
    
    response = client.get("/items/", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1

def test_update_item(client, user_token):
    headers = {"Authorization": f"Bearer {user_token}"}
    
    # 1. Create
    create_res = client.post("/items/", json={"name": "Keyboard", "price": 100}, headers=headers)
    item_id = create_res.json()["id"]
    
    # 2. Update
    response = client.put(
        f"/items/{item_id}",
        json={"name": "Mechanical Keyboard", "price": 120},
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Mechanical Keyboard"

def test_delete_item(client, user_token):
    headers = {"Authorization": f"Bearer {user_token}"}
    
    # 1. Create
    create_res = client.post("/items/", json={"name": "Monitor", "price": 300}, headers=headers)
    item_id = create_res.json()["id"]
    
    # 2. Delete
    response = client.delete(f"/items/{item_id}", headers=headers)
    assert response.status_code == 200 # Atau 204 No Content, tergantung desain API Anda
    
    # 3. Pastikan sudah terhapus
    get_res = client.get(f"/items/{item_id}", headers=headers)
    assert get_res.status_code == 404