"""Comando para ver el pedido sugerido: python -m pedidos historial.json"""
import json
import sys
from pathlib import Path

from pedidos.sugerido import sugerir_pedido

USO = "Uso: python -m pedidos <historial.json>"
SIN_HISTORIAL = "Tienda sin historial: tome el pedido a mano"
NADA_QUE_SUGERIR = "No hay productos para sugerir"


def _sin_repetidos(pares: list[tuple[str, object]]) -> dict:
    """Arma el diccionario de una visita; si un producto aparece dos veces, es un error.

    json.loads se queda en silencio con el último valor, y la otra cantidad se perdía.
    """
    visita = {}
    for sku, cantidad in pares:
        if sku in visita:
            raise ValueError(f"Producto repetido en una visita: {sku}")
        visita[sku] = cantidad
    return visita


def main(argumentos: list[str]) -> int:
    """Lee el historial de una tienda en JSON y muestra el pedido sugerido.

    El archivo es una lista de visitas, de la más vieja a la más reciente, por
    ejemplo [{"A01": 3}, {"A01": 2}]. Muestra una línea «sku: cantidad» por producto,
    o un mensaje si la tienda no tiene historial o si no hay nada que sugerir.

    Args:
        argumentos: lo que se escribió después de "python -m pedidos". Debe ser
            una sola ruta de archivo.

    Returns:
        0 si todo salió bien, 1 si el archivo no existe o trae datos inválidos,
        y 2 si no se dio exactamente un archivo.
    """
    if len(argumentos) != 1:
        print(USO, file=sys.stderr)
        return 2
    ruta = Path(argumentos[0])
    if not ruta.is_file():
        print(f"No se encontró el archivo: {ruta}", file=sys.stderr)
        return 1
    try:
        texto = ruta.read_text(encoding="utf-8")
        historial = json.loads(texto, object_pairs_hook=_sin_repetidos)
        sugerencia = sugerir_pedido(historial)
    except (ValueError, TypeError) as error:
        print(f"El historial no es válido: {error}", file=sys.stderr)
        return 1
    if sugerencia is None:
        print(SIN_HISTORIAL)
        return 0
    if not sugerencia:
        print(NADA_QUE_SUGERIR)
        return 0
    for sku, cantidad in sugerencia.items():
        print(f"{sku}: {cantidad}")
    return 0
