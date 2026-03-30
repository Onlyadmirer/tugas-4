# test_rbac.py

def test_admin_only_endpoint_success(client, admin_token):
    """Admin berhasil mengakses endpoint khusus admin."""
    headers = {"Authorization": f"Bearer {admin_token}"}
    
    # Asumsikan endpoint ini mewajibkan role='admin'
    response = client.delete("/admin/system-logs", headers=headers)
    
    # Asalkan bukan 403 Forbidden
    assert response.status_code in [200, 204, 404] 

def test_admin_only_endpoint_access_denied(client, user_token):
    """User biasa mendapatkan HTTP 403 saat mengakses endpoint admin."""
    headers = {"Authorization": f"Bearer {user_token}"}
    
    response = client.delete("/admin/system-logs", headers=headers)
    
    # Harus memunculkan error Forbidden (Access Denied)
    assert response.status_code == 403
    assert "detail" in response.json()

def test_unauthenticated_access_denied(client):
    """User yang tidak membawa token ditolak (HTTP 401)."""
    response = client.get("/items/")
    assert response.status_code == 401