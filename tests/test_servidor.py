"""Pruebas de la API de la demo local: python -m pedidos.servidor."""
import http.client
import json
import threading
from urllib.parse import urlsplit

import pytest

from pedidos.servidor import crear_servidor


def ruta_de_prueba():
    """Tres tiendas inventadas, nuevas para cada prueba."""
    return [
        {"id": "dona-rosa", "nombre": "Tienda Doña Rosa", "visitas": [
            {"A01": 3, "C02": 1, "L01": 2},
            {"A01": 2, "L01": 2},
            {"A01": 4, "C02": 2, "L01": 1, "G01": 1},
        ]},
        {"id": "la-18", "nombre": "Tienda La 18", "visitas": []},
        {"id": "san-andres", "nombre": "Granero San Andrés", "visitas": [
            {"A01": 2}, {"A01": 30}, {"A01": 2},
        ]},
    ]


@pytest.fixture
def url():
    servidor = crear_servidor(ruta_de_prueba(), puerto=0)
    hilo = threading.Thread(target=servidor.serve_forever, args=(0.05,), daemon=True)
    hilo.start()
    host, puerto = servidor.server_address[:2]
    yield f"http://{host}:{puerto}"
    servidor.shutdown()
    servidor.server_close()


def pedir(url, metodo="GET", cuerpo=None):
    """Hace la petición y devuelve (código, texto de la respuesta)."""
    datos = None
    if cuerpo is not None:
        datos = cuerpo if isinstance(cuerpo, bytes) else json.dumps(cuerpo).encode()
    partes = urlsplit(url)
    conexion = http.client.HTTPConnection(partes.hostname, partes.port, timeout=5)
    try:
        conexion.request(metodo, partes.path, body=datos,
                         headers={"Content-Type": "application/json"})
        respuesta = conexion.getresponse()
        return respuesta.status, respuesta.read().decode()
    finally:
        conexion.close()


def test_la_pagina_de_la_demo_carga(url):
    codigo, texto = pedir(url + "/")
    assert codigo == 200
    assert "Pedido sugerido" in texto


def test_el_servidor_solo_escucha_en_este_computador(url):
    assert url.startswith("http://127.0.0.1:")


def test_lista_las_tiendas_con_su_pedido_sugerido(url):
    codigo, texto = pedir(url + "/api/tiendas")
    tiendas = {t["id"]: t for t in json.loads(texto)}
    assert codigo == 200
    assert tiendas["dona-rosa"]["sugerido"] == {"A01": 3, "C02": 1, "L01": 2, "G01": 1}
    assert tiendas["san-andres"]["sugerido"] == {"A01": 12}


def test_una_tienda_nueva_no_tiene_sugerencia_y_trae_el_mensaje(url):
    _, texto = pedir(url + "/api/tiendas")
    nueva = next(t for t in json.loads(texto) if t["id"] == "la-18")
    assert nueva["sugerido"] is None
    assert nueva["mensaje"] == "Tienda sin historial: tome el pedido a mano"


def test_registrar_una_visita_recalcula_con_las_ultimas_3(url):
    # Últimas 3 de A01 quedan 2, 4 y 9: 15 / 3 = 5.
    codigo, texto = pedir(url + "/api/tiendas/dona-rosa/visitas", "POST", {"A01": 9})
    tienda = json.loads(texto)
    assert codigo == 201
    assert tienda["visitas"][-1] == {"A01": 9}
    assert tienda["sugerido"]["A01"] == 5


def test_una_cantidad_negativa_responde_400_y_no_se_guarda(url):
    codigo, texto = pedir(url + "/api/tiendas/dona-rosa/visitas", "POST", {"A01": -1})
    assert codigo == 400
    assert json.loads(texto)["error"] == "Cantidad no válida: A01 = -1"
    _, texto = pedir(url + "/api/tiendas")
    rosa = next(t for t in json.loads(texto) if t["id"] == "dona-rosa")
    assert len(rosa["visitas"]) == 3


@pytest.mark.parametrize(
    ("cuerpo", "mensaje"),
    [
        ({"A01": 2.5}, "Cantidad no válida: A01 = 2.5"),
        ({"A01": True}, "Cantidad no válida: A01 = True"),
        (b'{"A01": 1, "A01": 5}', "Producto repetido en una visita: A01"),
        (b"no es json", "El cuerpo debe ser un JSON"),
        ([{"A01": 1}], "Cada visita debe ser un diccionario"),
    ],
)
def test_datos_invalidos_responden_400_con_el_motivo(url, cuerpo, mensaje):
    codigo, texto = pedir(url + "/api/tiendas/dona-rosa/visitas", "POST", cuerpo)
    assert codigo == 400
    assert json.loads(texto)["error"] == mensaje


def test_una_tienda_que_no_existe_responde_404(url):
    codigo, _ = pedir(url + "/api/tiendas/no-existe/visitas", "POST", {"A01": 1})
    assert codigo == 404


def test_un_cuerpo_muy_grande_responde_413(url):
    cuerpo = json.dumps({f"P{i:05d}": 1 for i in range(2000)}).encode()
    codigo, _ = pedir(url + "/api/tiendas/dona-rosa/visitas", "POST", cuerpo)
    assert codigo == 413


@pytest.mark.parametrize(
    "ruta", ["/servidor.py", "/../sugerido.py", "/demo/ruta_del_dia.json"]
)
def test_no_entrega_archivos_que_no_son_de_la_pagina(url, ruta):
    codigo, _ = pedir(url + ruta)
    assert codigo == 404
