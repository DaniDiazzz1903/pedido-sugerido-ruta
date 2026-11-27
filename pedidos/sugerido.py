import math


def sugerir_pedido(historial):
    if not isinstance(historial, list):
        raise TypeError("El historial debe ser una lista")
    if not historial:
        return None
    ultimas = historial[-3:]
    totales = {}
    for visita in ultimas:
        if not isinstance(visita, dict):
            raise TypeError("Cada visita debe ser un diccionario")
        for sku, cantidad in visita.items():
            if type(cantidad) is not int or cantidad < 0:
                raise ValueError(f"Cantidad no válida: {sku} = {cantidad}")
            totales[sku] = totales.get(sku, 0) + cantidad
    return {sku: math.ceil(total / len(ultimas)) for sku, total in totales.items() if total > 0}
