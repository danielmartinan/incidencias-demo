import importlib

import pytest
from fastapi.testclient import TestClient

import app.main


@pytest.fixture
def client():
    """Cliente de pruebas con la API recién arrancada, sin datos de otros tests."""
    modulo = importlib.reload(app.main)
    return TestClient(modulo.app)
