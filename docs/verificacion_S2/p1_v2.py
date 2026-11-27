# Respuesta de la IA al prompt 1 ajustado (restricciones: Decimal, ROUND_HALF_UP, ValueError)
from decimal import Decimal, ROUND_HALF_UP


def calcular_total(items, descuento=0, iva=Decimal("0.19")):
    """Suma precio*cantidad, aplica el descuento (%) y luego el IVA.

    Raises:
        ValueError: si un precio o una cantidad es negativo, o si el descuento
            no está entre 0 y 100.
    """
    descuento = Decimal(str(descuento))
    if not Decimal("0") <= descuento <= Decimal("100"):
        raise ValueError("El descuento debe estar entre 0 y 100")
    subtotal = Decimal("0")
    for item in items:
        precio = Decimal(str(item["precio"]))
        cantidad = Decimal(str(item["cantidad"]))
        if precio < 0 or cantidad < 0:
            raise ValueError("Precio y cantidad no pueden ser negativos")
        subtotal += precio * cantidad
    total = subtotal * (1 - descuento / 100) * (1 + Decimal(str(iva)))
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
