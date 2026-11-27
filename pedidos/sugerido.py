"""HU-01: pedido sugerido de una tienda según sus últimas visitas."""
from collections import Counter

VISITAS_A_USAR = 3
ERROR_HISTORIAL = "El historial debe ser una lista"
ERROR_VISITA = "Cada visita debe ser un diccionario"


def normalizar_codigo(sku: str) -> str:
    """Devuelve el código sin espacios y en mayúsculas: " a01 " -> "A01"."""
    return sku.strip().upper()


def _validar_visita(visita: dict) -> None:
    """Revisa que la visita tenga códigos de producto y cantidades válidos.

    Raises:
        TypeError: si la visita no es un diccionario.
        ValueError: si un código de producto no es un texto con contenido, o si una
            cantidad es negativa, no es un entero o es True/False.
    """
    if not isinstance(visita, dict):
        raise TypeError(ERROR_VISITA)
    for sku, cantidad in visita.items():
        if not isinstance(sku, str) or not normalizar_codigo(sku):
            raise ValueError(f"Producto no válido: {sku!r}")
        # bool es un tipo de int en Python, por eso se compara el tipo exacto.
        if type(cantidad) is not int or cantidad < 0:
            raise ValueError(f"Cantidad no válida: {sku} = {cantidad}")


def sugerir_pedido(historial: list[dict[str, int]]) -> dict[str, int] | None:
    """Sugiere el pedido de una tienda con el promedio de sus últimas visitas.

    Args:
        historial: visitas de la más vieja a la más reciente. Cada visita es un
            diccionario {sku: cantidad}.

    Returns:
        Un diccionario nuevo {sku: cantidad sugerida}, con el promedio de las
        últimas 3 visitas redondeado hacia arriba (un producto que no se pidió en
        una visita cuenta como 0). Los códigos se comparan sin espacios y en
        mayúsculas. Los productos que dan 0 no aparecen.
        None si la tienda no tiene visitas.

    Raises:
        TypeError: si el historial no es una lista o una visita no es un diccionario.
        ValueError: si una cantidad no es un entero de 0 en adelante.

    Example:
        >>> sugerir_pedido([{"A01": 3}, {"A01": 2}, {"A01": 4}])
        {'A01': 3}
    """
    if not isinstance(historial, list):
        raise TypeError(ERROR_HISTORIAL)
    if not historial:
        return None
    ultimas = historial[-VISITAS_A_USAR:]
    totales = Counter()
    for visita in ultimas:
        _validar_visita(visita)
        for sku, cantidad in visita.items():
            totales[normalizar_codigo(sku)] += cantidad
    visitas = len(ultimas)
    # División entera redondeando hacia arriba, sin pasar por decimales (float).
    return {
        sku: (total + visitas - 1) // visitas
        for sku, total in totales.items()
        if total > 0
    }
