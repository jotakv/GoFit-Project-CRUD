from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def cliente():
    with TestClient(app) as client:
        yield client


@pytest.fixture
def simular_db(monkeypatch):
    def preparar(modulo):
        fabrica = MagicMock()
        monkeypatch.setattr(modulo, "conexion", fabrica)
        return fabrica.return_value.__enter__.return_value
    return preparar
