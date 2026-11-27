"""Pruebas de sugerir_pedido (HU-01), escritas antes del código."""
import pytest

from pedidos.sugerido import sugerir_pedido


# Casos normales

def test_escenario_1_dona_rosa_sugiere_el_promedio_de_tres_visitas():
    historial = [{"A01": 3}, {"A01": 2}, {"A01": 4}]
    assert sugerir_pedido(historial) == {"A01": 3}


def test_un_producto_que_falto_en_una_visita_cuenta_como_cero():
    historial = [{"A01": 2, "C02": 1}, {"A01": 2}, {"A01": 2, "C02": 2}]
    assert sugerir_pedido(historial) == {"A01": 2, "C02": 1}


# Casos límite

def test_redondea_hacia_arriba():
    historial = [{"A01": 1}, {"A01": 1}, {"A01": 2}]
    assert sugerir_pedido(historial) == {"A01": 2}


def test_con_una_sola_visita_sugiere_lo_mismo():
    assert sugerir_pedido([{"L01": 5}]) == {"L01": 5}


def test_con_mas_de_tres_visitas_solo_cuentan_las_ultimas_tres():
    historial = [{"A01": 10}, {"A01": 1}, {"A01": 1}, {"A01": 1}]
    assert sugerir_pedido(historial) == {"A01": 1}


def test_un_producto_en_cero_no_aparece():
    assert sugerir_pedido([{"A01": 0}, {"A01": 0}]) == {}


# Casos de error

def test_escenario_2_tienda_sin_historial_devuelve_none():
    assert sugerir_pedido([]) is None


def test_cantidad_negativa_lanza_value_error():
    with pytest.raises(ValueError, match="Cantidad no válida: A01 = -2"):
        sugerir_pedido([{"A01": -2}])


@pytest.mark.parametrize("historial", [None, "A01:3", {"A01": 3}])
def test_si_el_historial_no_es_una_lista_lanza_type_error(historial):
    with pytest.raises(TypeError):
        sugerir_pedido(historial)


# Casos encontrados probando a mano la primera versión


@pytest.mark.parametrize("cantidad", [2.5, True, "3"])
def test_cantidad_que_no_es_entero_lanza_value_error(cantidad):
    with pytest.raises(ValueError, match="Cantidad no válida: A01"):
        sugerir_pedido([{"A01": cantidad}])


@pytest.mark.parametrize("visita", [None, "A01:3", ["A01", 3]])
def test_una_visita_que_no_es_diccionario_lanza_type_error(visita):
    with pytest.raises(TypeError):
        sugerir_pedido([{"A01": 3}, visita])


# Pruebas de abuso de la revisión de la semana 6


@pytest.mark.parametrize("sku", [None, 101, "", "   "])
def test_un_codigo_de_producto_invalido_lanza_value_error(sku):
    with pytest.raises(ValueError, match="Producto no válido"):
        sugerir_pedido([{sku: 3}])


def test_el_mismo_producto_con_espacios_o_minusculas_se_cuenta_junto():
    historial = [{" A01 ": 2}, {"a01": 2}, {"A01": 2}]
    assert sugerir_pedido(historial) == {"A01": 2}


def test_redondea_bien_con_totales_muy_grandes():
    total = 3 * 10**17 + 1
    historial = [{"A01": total}, {}, {}]
    assert sugerir_pedido(historial) == {"A01": 10**17 + 1}
