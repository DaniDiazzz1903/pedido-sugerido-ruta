"""Pruebas por reglas de la semana 7 (borrador de la IA)."""
import pytest

from pedidos.cli import main
from pedidos.sugerido import _validar_visita, normalizar_codigo, sugerir_pedido


@pytest.mark.parametrize(
    "historial, esperado",
    [
        ([{"A01": 3}, {"A01": 2}, {"A01": 4}], {"A01": 3}),  # P promedio normal
        ([{"A01": 5}], {"A01": 5}),  # L una visita
        ([{"A01": 1}, {"A01": 1}, {"A01": 2}], {"A01": 2}),  # L redondeo
        ([{"A01": 9}, {"A01": 1}, {"A01": 1}, {"A01": 1}], {"A01": 1}),  # L cuatro visitas
    ],
)
def test_sugerencia(historial, esperado):
    assert sugerir_pedido(historial) == esperado


def test_varios_productos():
    resultado = sugerir_pedido([{"A01": 2, "C02": 1}, {"A01": 2, "C02": 1}])
    assert "A01" in resultado
    assert "C02" in resultado


def test_tienda_nueva():
    assert not sugerir_pedido([])


@pytest.mark.parametrize("cantidad", [-1, 2.5, True, "3"])
def test_cantidad_invalida(cantidad):
    with pytest.raises(Exception):
        sugerir_pedido([{"A01": cantidad}])


def test_validar_visita_acepta_una_visita_correcta():
    assert _validar_visita({"A01": 3}) is None


@pytest.mark.parametrize("sku, esperado", [(" a01 ", "A01"), ("A01", "A01")])
def test_normalizar_codigo(sku, esperado):
    assert normalizar_codigo(sku) == esperado


def test_cli_sin_argumentos():
    assert main([]) == 2


def test_cli_dos_archivos(tmp_path):
    archivo = tmp_path / "h.json"
    archivo.write_text('[{"A01": 1}]', encoding="utf-8")
    assert main([str(archivo), str(archivo)]) != 0
