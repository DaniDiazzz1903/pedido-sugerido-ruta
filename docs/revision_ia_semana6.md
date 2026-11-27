# Segunda revisión con IA (semana 6)

Respuesta del asistente (Claude) al prompt de revisión de la entrada 7 de la bitácora,
sobre `pedidos/sugerido.py` del commit `8c818c0`. Se copia tal cual; la verificación
de cada punto está en la sección 3 de `revision_seguridad.md`.

## Problemas que estoy seguro de que existen

| # | Línea | Problema | Criterio | Severidad | Corrección sugerida |
|---|---|---|---|---|---|
| 1 | 19-22 (`_validar_visita`) | Solo se revisa la cantidad, no el código del producto. Un sku `None`, un número o un texto vacío pasan y aparecen en la sugerencia. | Validación de entradas | Media | Exigir que el sku sea un texto no vacío y lanzar `ValueError` si no lo es. |
| 2 | 19-22 y 54 | Un mismo producto escrito con espacios (`" A01 "`) se cuenta como otro producto, así que su cantidad se reparte y la sugerencia sale más baja. | Corrección | Media | Quitar los espacios del sku antes de sumar. |

## Sospechas que tendrías que comprobar

| # | Línea | Sospecha | Criterio | Severidad | Qué comprobar |
|---|---|---|---|---|---|
| 3 | 21 | No hay un máximo para la cantidad: un error al digitar (por ejemplo 2000 en vez de 20) se convertiría en una sugerencia enorme. | Validación de entradas | Media | Probar con una cantidad muy grande. |
| 4 | 50 | Si el historial es muy largo, procesarlo podría ser lento o gastar mucha memoria. | Rendimiento | Baja | Medir con un historial de un millón de visitas. |
| 5 | 22 | El mensaje de error incluye el valor que llegó; si fuera un dato sensible quedaría en los registros. | Información expuesta | Baja | Revisar qué datos pueden llegar en una visita. |
| 6 | 54 | `Counter.update` podría modificar los diccionarios del historial que se recibe. | Corrección | Media | Comprobar que el historial queda igual después de llamar la función. |
| 7 | 56 | La división `total / len(ultimas)` usa decimales de punto flotante; con totales muy grandes podría perder precisión y redondear mal. | Corrección | Baja | Probar con un total mayor que 2⁵³. |
