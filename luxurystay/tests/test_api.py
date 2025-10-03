from fastapi.testclient import TestClient
from luxurystay.app.main import app

client = TestClient(app)

def test_crear_reserva():
    data = {
        "cliente": "Pedro",
        "habitacion": "Suite Deluxe",
        "fecha_inicio": "2025-10-20",
        "fecha_fin": "2025-10-22"
    }
    response = client.post("/reservas", json=data)
    assert response.status_code == 200
    assert response.json()["cliente"] == "Pedro"

def test_reserva_conflictiva():
    data = {
        "cliente": "Ana",
        "habitacion": "Suite Deluxe",
        "fecha_inicio": "2025-10-21",
        "fecha_fin": "2025-10-23"
    }
    response = client.post("/reservas", json=data)
    assert response.status_code == 400
