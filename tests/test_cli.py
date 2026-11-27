"""Pruebas del comando: python -m pedidos historial.json"""
import json

from pedidos.cli import main


def escribir(tmp_path, datos):
    archivo = tmp_path / "historial.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")
    return str(archivo)


def test_muestra_el_pedido_sugerido(tmp_path, capsys):
    archivo = escribir(tmp_path, [{"A01": 3}, {"A01": 2}, {"A01": 4}])
    assert main([archivo]) == 0
    assert capsys.readouterr().out == "A01: 3\n"


def test_tienda_sin_historial_muestra_el_mensaje(tmp_path, capsys):
    assert main([escribir(tmp_path, [])]) == 0
    assert capsys.readouterr().out == "Tienda sin historial: tome el pedido a mano\n"


def test_avisa_si_el_archivo_no_existe(tmp_path, capsys):
    assert main([str(tmp_path / "no_existe.json")]) == 1
    assert "No se encontró el archivo" in capsys.readouterr().err


def test_avisa_si_el_historial_tiene_un_dato_malo(tmp_path, capsys):
    assert main([escribir(tmp_path, [{"A01": -2}])]) == 1
    assert "Cantidad no válida: A01 = -2" in capsys.readouterr().err


def test_explica_como_se_usa_si_no_le_dan_archivo(capsys):
    assert main([]) == 2
    assert "Uso: python -m pedidos" in capsys.readouterr().err


# Defectos encontrados al armar la tabla de casos de la semana 7


def test_si_no_hay_nada_que_sugerir_lo_dice(tmp_path, capsys):
    assert main([escribir(tmp_path, [{"A01": 0}, {"C02": 0}])]) == 0
    assert capsys.readouterr().out == "No hay productos para sugerir\n"


def test_un_producto_repetido_en_la_misma_visita_es_un_error(tmp_path, capsys):
    archivo = tmp_path / "historial.json"
    archivo.write_text('[{"A01": 1, "A01": 5}]', encoding="utf-8")
    assert main([str(archivo)]) == 1
    assert "Producto repetido en una visita: A01" in capsys.readouterr().err
