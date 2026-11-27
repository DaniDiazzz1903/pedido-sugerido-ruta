"""Pruebas de la semana 7: particiones, valores límite y tablas de decisión.

Cada fila lleva un comentario con el código del caso en registro_pruebas.md
(P = partición, L = límite, R = fila de una tabla de decisión). Cada resultado
esperado sale de la regla (el contrato de la HU-01), no de correr el código.
"""
import json

import pytest

from pedidos.cli import main
from pedidos.sugerido import normalizar_codigo, sugerir_pedido

# ---------------------------------------------------------------------------
# Regla 1: el código del producto
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "sku, esperado",
    [
        ("A01", "A01"),  # P1 código normal
        (" a01 ", "A01"),  # P2 con espacios y en minúsculas
        ("c02\n", "C02"),  # P3 con salto de línea al final
        ("Ñ01", "Ñ01"),  # P4 con ñ
    ],
)
def test_codigos_validos_se_normalizan(sku, esperado):
    assert normalizar_codigo(sku) == esperado
    assert sugerir_pedido([{sku: 2}]) == {esperado: 2}


@pytest.mark.parametrize(
    "sku",
    [
        None,  # P5 no es texto
        101,  # P6 un número
        True,  # P7 True (es un int en Python)
        "",  # L1 texto vacío
        "   ",  # L2 solo espacios
    ],
)
def test_codigos_invalidos_lanzan_value_error(sku):
    with pytest.raises(ValueError, match=r"^Producto no válido: "):
        sugerir_pedido([{sku: 2}])


# ---------------------------------------------------------------------------
# Regla 2: la cantidad
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "cantidad, esperado",
    [
        (0, {}),  # L3 el menor valor válido: 0, no aparece
        (1, {"A01": 1}),  # L4 el menor que aparece
        (10**6, {"A01": 10**6}),  # P8 una cantidad grande (el aviso es de la HU-07)
    ],
)
def test_cantidades_validas(cantidad, esperado):
    assert sugerir_pedido([{"A01": cantidad}]) == esperado


@pytest.mark.parametrize(
    "cantidad",
    [
        -1,  # L5 el primer valor que no sirve
        2.5,  # P9 decimal
        1.0,  # P10 decimal que parece entero
        False,  # P11 booleano
        "3",  # P12 texto
        None,  # P13 vacío
    ],
)
def test_cantidades_invalidas_lanzan_value_error(cantidad):
    with pytest.raises(ValueError, match=r"^Cantidad no válida: A01 = "):
        sugerir_pedido([{"A01": cantidad}])


# ---------------------------------------------------------------------------
# Regla 3: el cálculo de la sugerencia
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "historial, esperado",
    [
        ([{"A01": 5}], {"A01": 5}),  # L6 una visita
        ([{"A01": 9}, {"A01": 2}], {"A01": 6}),  # L7 dos visitas: 11 / 2 = 5,5
        ([{"A01": 9}, {"A01": 1}, {"A01": 2}], {"A01": 4}),  # L8 tres visitas: 12 / 3
        ([{"A01": 9}, {"A01": 1}, {"A01": 1}, {"A01": 1}], {"A01": 1}),  # L9 cuatro
    ],
)
def test_limites_del_numero_de_visitas(historial, esperado):
    assert sugerir_pedido(historial) == esperado


@pytest.mark.parametrize(
    "cantidades, esperado",
    [
        ((2, 2, 2), 2),  # L10 total 6: división exacta
        ((2, 2, 3), 3),  # L11 total 7: sobra 1, sube
        ((2, 3, 3), 3),  # L12 total 8: sobra 2, sube
    ],
)
def test_limites_del_redondeo_hacia_arriba(cantidades, esperado):
    historial = [{"A01": c} for c in cantidades]
    assert sugerir_pedido(historial) == {"A01": esperado}


# Tabla de decisión de un producto. C1: ¿hay visitas? C2: ¿el producto aparece
# en las últimas 3? C3: ¿su total es mayor que 0?


@pytest.mark.parametrize(
    "historial, esperado",
    [
        ([], None),  # R1 C1 no: tienda sin historial
        ([{"A02": 5}, {"C02": 1}, {"C02": 1}, {"C02": 1}], {"C02": 1}),  # R2 C2 no
        ([{"A01": 0}, {"A01": 0}], {}),  # R3 C3 no
        ([{"A01": 3}, {"A01": 2}, {"A01": 4}], {"A01": 3}),  # R4 todo sí
    ],
)
def test_tabla_de_decision_de_un_producto(historial, esperado):
    assert sugerir_pedido(historial) == esperado


def test_no_cambia_el_historial_que_recibe():
    historial = [{" a01 ": 2}, {"A01": 1}]
    copia = [dict(v) for v in historial]
    sugerir_pedido(historial)
    assert historial == copia  # P14 la lista y sus visitas quedan iguales


# ---------------------------------------------------------------------------
# Regla 4: el comando python -m pedidos
# ---------------------------------------------------------------------------

# Tabla de decisión. C1: ¿llegó un solo argumento? C2: ¿es un archivo?
# C3: ¿es un JSON sin productos repetidos? C4: ¿el historial es válido?


def archivo_con(tmp_path, texto):
    archivo = tmp_path / "historial.json"
    archivo.write_text(texto, encoding="utf-8")
    return str(archivo)


def test_r5_con_dos_archivos_explica_el_uso(tmp_path, capsys):
    archivo = archivo_con(tmp_path, "[]")
    assert main([archivo, archivo]) == 2  # R5 C1 no
    captura = capsys.readouterr()
    assert captura.out == ""
    assert "Uso: python -m pedidos" in captura.err


def test_r6_con_una_carpeta_avisa(tmp_path, capsys):
    assert main([str(tmp_path)]) == 1  # R6 C2 no
    assert "No se encontró el archivo" in capsys.readouterr().err


def test_r7_con_un_json_incompleto_avisa(tmp_path, capsys):
    assert main([archivo_con(tmp_path, '[{"A01": 3}')]) == 1  # R7 C3 no
    assert "El historial no es válido" in capsys.readouterr().err


def test_r8_con_un_historial_que_no_es_lista_avisa(tmp_path, capsys):
    assert main([archivo_con(tmp_path, '{"A01": 3}')]) == 1  # R8 C4 no
    assert "El historial no es válido" in capsys.readouterr().err


# R9 (todo sí) está en las pruebas de los historiales de la tienda, abajo.

# ---------------------------------------------------------------------------
# Datos sintéticos (fixture historiales)
# ---------------------------------------------------------------------------

# Resultado esperado escrito a mano a partir de la regla.
ESPERADOS = {
    "Tienda Doña Rosa (Las Granjas)": {"A01": 3, "C02": 1, "L01": 2, "G01": 1},
    "Tienda La 18 (Cándido Leguízamo)": None,
    "Minimercado El Paisa (Quebracho)": {"C01": 3, "L01": 1},
    "Tienda Ñapa de Doña Ángela (Altico)": {"A01": 2},
    "Granero San Andrés (Santa Inés)": {"A01": 12},
}


@pytest.mark.parametrize("tienda", list(ESPERADOS))
def test_sugerencia_de_cada_tienda_de_la_ruta(historiales, tienda):
    assert sugerir_pedido(historiales[tienda]) == ESPERADOS[tienda]


def test_el_comando_muestra_la_sugerencia_de_dona_rosa(historiales, tmp_path, capsys):
    texto = json.dumps(historiales["Tienda Doña Rosa (Las Granjas)"])
    assert main([archivo_con(tmp_path, texto)]) == 0  # R9 todo sí
    assert capsys.readouterr().out == "A01: 3\nC02: 1\nL01: 2\nG01: 1\n"
