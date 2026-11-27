# Respuesta de la IA al prompt 1 (versión original)
def calcular_total(items, descuento=0, iva=0.19):
    """Suma precio*cantidad, aplica el descuento (%) y luego el IVA. Redondea a 2 decimales."""
    subtotal = sum(item["precio"] * item["cantidad"] for item in items)
    con_descuento = subtotal * (1 - descuento / 100)
    return round(con_descuento * (1 + iva), 2)
