from app import app

def test_index():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["status"] == "running"

def test_products():
    client = app.test_client()
    res = client.get("/products")
    assert res.status_code == 200
    assert len(res.get_json()["products"]) == 2

def test_health():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "healthy"
