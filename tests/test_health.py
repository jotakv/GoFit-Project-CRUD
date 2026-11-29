from app import main


def test_health(cliente):
    respuesta = cliente.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "ok", "aplicacion": "GoFit"}


def test_swagger(cliente):
    assert cliente.get("/docs").status_code == 200
    respuesta = cliente.get("/openapi.json")
    assert respuesta.status_code == 200
    assert set(respuesta.json()["paths"]) == {"/health", "/health/db", "/socios"}


def test_health_db(cliente, simular_db):
    db = simular_db(main)
    respuesta = cliente.get("/health/db")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "ok", "base_datos": "conectada"}
    db.execute.assert_called_once_with("SELECT 1")
