from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_pegar_item_sucesso():
    response = client.get("/items/1")
    assert response.status_code == 200
    assert response.json() == {"item_id": 1, "nome": "Item 1"}


def test_pegar_item_nao_encontrado():
    response = client.get("/items/3")
    assert response.status_code == 404
    assert response.json() == {"detail": "Item não existe"}
