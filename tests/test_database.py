import os

import psycopg
import pytest

from app.database import conexion


def test_sin_configuracion(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    with pytest.raises(psycopg.OperationalError):
        with conexion():
            pass


@pytest.mark.parametrize("ruta", ["/health/db", "/socios"])
def test_fallo_conexion(cliente, ruta, monkeypatch):
    def fallar(*args, **kwargs):
        raise psycopg.OperationalError("dato-privado")

    monkeypatch.setenv("DATABASE_URL", "url-de-prueba")
    monkeypatch.setattr(psycopg, "connect", fallar)
    respuesta = cliente.get(ruta)
    assert respuesta.status_code == 503
    assert respuesta.json() == {"detail": "Base de datos no disponible"}


def test_integracion_postgres(cliente, monkeypatch):
    url = os.getenv("TEST_DATABASE_URL")
    if not url:
        pytest.skip("Requiere TEST_DATABASE_URL y los tres scripts en una base aislada")
    monkeypatch.setenv("DATABASE_URL", url)
    with conexion() as db:
        assert db.execute("SHOW timezone").fetchone()["TimeZone"] == "Europe/Madrid"
    assert cliente.get("/health/db").status_code == 200
    respuesta = cliente.get("/socios")
    assert respuesta.status_code == 200
    assert "ana@example.com" in [fila["email"] for fila in respuesta.json()]
