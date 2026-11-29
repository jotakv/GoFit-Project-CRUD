import psycopg
import pytest

from app import socios


ANA = {
    "id": 1, "nombre": "Ana", "apellidos": "Ejemplo", "email": "ana@example.com",
    "telefono": None, "fecha_alta": "2026-11-29", "activo": True,
}


@pytest.mark.parametrize("filas", [[], [ANA]])
def test_lista(cliente, simular_db, filas):
    db = simular_db(socios)
    db.execute.return_value.fetchall.return_value = filas
    respuesta = cliente.get("/socios")
    assert respuesta.status_code == 200
    assert respuesta.json() == filas


def test_error_sql(cliente, simular_db):
    db = simular_db(socios)
    db.execute.side_effect = psycopg.ProgrammingError("dato-privado")
    respuesta = cliente.get("/socios")
    assert respuesta.status_code == 500
    assert respuesta.json() == {"detail": "Error interno de base de datos"}
