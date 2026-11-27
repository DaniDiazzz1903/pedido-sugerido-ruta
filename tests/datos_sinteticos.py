"""Datos de prueba inventados: historiales de cinco tiendas de una ruta en Neiva.

Ningún nombre ni cantidad es real. Los códigos de producto son del catálogo de
prueba: A01 Arroz Diana 500 g (paca), A02 Arroz Roa 500 g (paca), C01 Aceite
Premier 1000 ml, C02 Aceite Premier 3000 ml, L01 Leche entera (paca x 6) y G01
Galletas Saltín (caja x 12).
"""


def crear_historiales() -> dict[str, list[dict[str, int]]]:
    """Devuelve un diccionario nuevo cada vez: nombre de la tienda y su historial."""
    return {
        # Compra parejo: 3, 2 y 4 pacas de arroz (escenario 1 de la HU-01).
        "Tienda Doña Rosa (Las Granjas)": [
            {"A01": 3, "C02": 1, "L01": 2},
            {"A01": 2, "L01": 2},
            {"A01": 4, "C02": 2, "L01": 1, "G01": 1},
        ],
        # Tienda nueva, sin visitas (escenario 2 de la HU-01).
        "Tienda La 18 (Cándido Leguízamo)": [],
        # Dejó de pedir arroz Roa hace 4 visitas: ya no se le sugiere.
        "Minimercado El Paisa (Quebracho)": [
            {"A02": 6},
            {"C01": 2},
            {"C01": 3, "L01": 1},
            {"C01": 2},
        ],
        # Códigos escritos de distintas formas y un producto en cero.
        "Tienda Ñapa de Doña Ángela (Altico)": [
            {" a01 ": 1, "G01": 0},
            {"A01": 1},
            {"a01": 2, "g01": 0},
        ],
        # Pico de diciembre: una visita con 30 pacas sube el promedio.
        "Granero San Andrés (Santa Inés)": [
            {"A01": 2},
            {"A01": 30},
            {"A01": 2},
        ],
    }
