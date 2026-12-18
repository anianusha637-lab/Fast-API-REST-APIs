from fastapi.testclient import TestClient
from main import app, products
import main

client = TestClient(app)

def setup_function():
    products.clear()
    main.next_id = 1

VALID = {'name': 'Keyboard', 'price': 999.5, 'quantity': 10, 'category': 'Electronics'}

def test_crud_lifecycle():
    created = client.post('/products', json=VALID)
    assert created.status_code == 201
    assert created.json()['id'] == 1
    assert len(client.get('/products').json()) == 1
    assert client.get('/products/1').json()['name'] == 'Keyboard'
    changed = {**VALID, 'price': 899}
    assert client.put('/products/1', json=changed).json()['price'] == 899
    assert client.delete('/products/1').status_code == 204
    assert client.get('/products/1').status_code == 404

def test_invalid_inputs():
    for data in [{**VALID, 'price': -5}, {**VALID, 'quantity': -1}, {**VALID, 'name': 'A'}, {**VALID, 'extra': 1}, {**VALID, 'price': 'abc'}]:
        assert client.post('/products', json=data).status_code == 422
    assert client.post('/products', json={}).status_code == 422

def test_missing_products():
    assert client.get('/products/999').status_code == 404
    assert client.put('/products/999', json=VALID).status_code == 404
    assert client.delete('/products/999').status_code == 404
