"""Fixtures compartidas por las pruebas."""
import pytest
from datos_sinteticos import crear_historiales


@pytest.fixture
def historiales():
    """Los historiales inventados de cinco tiendas, nuevos para cada prueba."""
    return crear_historiales()
