# Contrato de la HU-01: sugerir_pedido

Este contrato se escribió en la semana 5, antes del código, se actualizó en la semana 6 con lo que cambió en la revisión de seguridad y en la semana 7 con los defectos que encontró la tabla de casos.

## Historia de usuario

**HU-01 (Must).** Como vendedor de ruta, quiero ver el pedido sugerido de cada tienda según sus últimas 3 visitas para no olvidar los productos que siempre lleva.

**Criterios de aceptación**

- **Escenario 1: pedido sugerido.** Dado que la Tienda Doña Rosa pidió 3, 2 y 4 pacas de Arroz Diana 500 g en sus últimas 3 visitas, cuando abro su visita, entonces la app sugiere 3 pacas de Arroz Diana 500 g.
- **Escenario 2 (error): tienda sin historial.** Dado que la Tienda La 18 es nueva y no tiene visitas, cuando abro su visita, entonces la app muestra «Tienda sin historial: tome el pedido a mano» y no sugiere cantidades.

## Contrato de la función

**Nombre y firma**

```python
def sugerir_pedido(historial: list[dict[str, int]]) -> dict[str, int] | None
```

Archivo: `pedidos/sugerido.py`

**Qué recibe**

El historial de pedidos de una tienda: una lista de visitas, de la más vieja a la más reciente. Cada visita es un diccionario con el código del producto (sku) y la cantidad que pidió, por ejemplo `{"A01": 3, "C02": 1}`.

**Qué devuelve**

- Un diccionario nuevo con el código de cada producto y la cantidad sugerida.
- `None` si la tienda no tiene visitas (escenario 2). Con eso la app muestra el mensaje para tomar el pedido a mano.

**Cómo se calcula**

1. Se usan solo las últimas 3 visitas (o las que haya, si son menos).
2. Para cada producto que aparezca en esas visitas, se suman sus cantidades. Si en una visita no lo pidió, cuenta como 0.
3. La suma se divide entre el número de visitas usadas y se **redondea hacia arriba**, para que al tendero no le falte producto.
4. Si un producto da 0, no aparece en la sugerencia.

**Supuestos y casos límite**

- Lista vacía: devuelve `None`.
- Una sola visita: sugiere lo mismo que pidió esa vez.
- Más de 3 visitas: las más viejas no cuentan.
- Solo se revisan las últimas 3 visitas: si una visita más vieja tiene un dato malo, no se tiene en cuenta y no impide la sugerencia.
- El código del producto (sku) debe ser un texto con contenido; se compara sin espacios y en mayúsculas, así que " a01 " y "A01" son el mismo producto (semana 6). Si no es un texto con contenido, lanza `ValueError` con el mensaje `Producto no válido: <sku>`.
- Las cantidades son números enteros de 0 en adelante, en la unidad de venta (paca, caja o unidad).
- No cambia la lista que recibe.
- Error: si una cantidad es negativa, no es un número entero o es `True`/`False`, lanza `ValueError` con el mensaje `Cantidad no válida: <sku> = <valor>`.
- Error: si el historial no es una lista, o una visita no es un diccionario, lanza `TypeError`.

**Ejemplos (entrada → salida)**

| # | Entrada | Salida |
|---|---|---|
| 1 | `[{"A01": 3}, {"A01": 2}, {"A01": 4}]` | `{"A01": 3}` |
| 2 | `[{"A01": 2, "C02": 1}, {"A01": 2}, {"A01": 2, "C02": 2}]` | `{"A01": 2, "C02": 1}` |
| 3 | `[{"A01": 1}, {"A01": 1}, {"A01": 2}]` | `{"A01": 2}` (4 / 3 = 1,33, hacia arriba) |
| 4 | `[]` | `None` |
| 5 | `[{"A01": -2}]` | `ValueError: Cantidad no válida: A01 = -2` |

## El comando `python -m pedidos` (semanas 6 y 7)

- Con un archivo JSON con el historial de una tienda, muestra una línea «sku: cantidad» por producto y termina con código 0.
- Si la lista está vacía, muestra «Tienda sin historial: tome el pedido a mano».
- Si hay visitas pero ningún producto que sugerir (todo en 0), muestra «No hay productos para sugerir» (semana 7).
- Si la ruta no existe o es una carpeta, dice «No se encontró el archivo» y termina con código 1.
- Si el JSON está mal escrito, no es una lista, trae un dato inválido o repite un producto en la misma visita, dice «El historial no es válido» con el motivo y termina con código 1 (lo del producto repetido es de la semana 7).
- Si no recibe exactamente un archivo, muestra cómo se usa y termina con código 2.
