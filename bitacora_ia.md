# Bitácora de uso de IA

Proyecto: Pedido sugerido para la ruta (app de pedidos tienda a tienda)
Estudiante: Daniel Fernando Díaz
Funcionalidad: HU-01 Ver el pedido sugerido de cada tienda según sus últimas 3 visitas
Asistente usado: Claude (Anthropic), modo chat

## Entradas

### Entrada 1

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un desarrollador de Python que trabaja con pruebas primero (TDD).
  >
  > **Contexto:** mi proyecto final es una app para el vendedor de ruta de una distribuidora de víveres. Voy a construir la HU-01 (Must): «Como vendedor de ruta, quiero ver el pedido sugerido de cada tienda según sus últimas 3 visitas para no olvidar los productos que siempre lleva». Escenario 1: si la Tienda Doña Rosa pidió 3, 2 y 4 pacas de Arroz Diana, se sugieren 3. Escenario 2: una tienda sin visitas no recibe sugerencia.
  >
  > **Tarea:** con el contrato que te pego (firma, qué recibe, qué devuelve, casos límite y ejemplos), escribe las pruebas con pytest: al menos 2 casos normales, 2 de límite y 1 de error. Todavía no escribas la función.
  >
  > **Restricciones:** solo pytest; cada resultado esperado debe salir del contrato. [contrato]

  El asistente propuso 9 pruebas: 2 normales (Doña Rosa y un producto que falta en una visita), 4 de límite (redondeo hacia arriba, una sola visita, más de 3 visitas y un producto en cero) y 3 de error (lista vacía, cantidad negativa e historial que no es lista).
- **Decisión:** Aceptada
- **Por qué:** Cada prueba sale del contrato y cubre los dos escenarios de la HU-01. La de redondeo usa 1, 1 y 2 (promedio 1,33), un caso donde redondear hacia arriba y redondear normal dan resultados distintos (2 y 1).
- **Verificación:** Corrí `pytest` sin la función: falló al importar `pedidos.sugerido`, que es el rojo esperado. Revisé a mano el resultado esperado de cada prueba con el contrato.
- **Commit relacionado:** `ba34335` Contrato de la HU-01 en el README y pruebas de sugerir_pedido (en rojo)

### Entrada 2

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Implementa `sugerir_pedido(historial)` según el contrato del README y haz pasar las pruebas de `tests/test_sugerido.py`, sin modificarlas». El asistente usó `historial[-3:]`, un diccionario para sumar las cantidades y `math.ceil` para redondear hacia arriba.
- **Decisión:** Aceptada con cambios
- **Por qué:** Pasaron las 11 pruebas, pero el contrato dice que las cantidades deben ser enteros de 0 en adelante, y el código solo revisaba que no fueran negativas. Probando a mano encontré cuatro problemas: aceptaba 2.5 (sugería 3), aceptaba `True` como si fuera 1, con el texto «3» salía un `TypeError` de Python en vez del `ValueError` del contrato, y si una visita era `None` el error era `AttributeError`.
- **Verificación:** Escribí 6 pruebas nuevas para esos casos y las vi fallar en su propio commit. Con el cambio pasaron las 17, y no modifiqué ninguna prueba anterior.
- **Commit relacionado:** `bca90fd` Seis pruebas más encontradas probando a mano (en rojo) y `6b49540` implementación en verde

### Entrada 3

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Para corregir lo de la entrada 2, el asistente propuso revisar las cantidades con `isinstance(cantidad, int)`.
- **Decisión:** Rechazada
- **Por qué:** En Python, `True` y `False` son enteros, así que `isinstance(True, int)` da `True` y la cantidad `True` seguiría pasando como 1. Usé `type(cantidad) is not int`, que compara el tipo exacto.
- **Verificación:** Lo probé en la consola: `isinstance(True, int)` da `True` y `type(True) is int` da `False`. La prueba con `True` falla con `isinstance` y pasa con `type`.
- **Commit relacionado:** `6b49540` Implementación de sugerir_pedido (HU-01) con todas las pruebas en verde

### Entrada 4

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Refactoriza `pedidos/sugerido.py` sin cambiar su comportamiento: saca los valores fijos a constantes con nombre, separa la validación de cada visita y agrega docstrings con lo que recibe, devuelve y lanza». El asistente sacó el 3 a `VISITAS_A_USAR`, pasó la validación a `_validar_visita`, usó `Counter` para sumar y escribió los docstrings con un ejemplo.
- **Decisión:** Aceptada
- **Por qué:** El 3 ya no es un número suelto en el código, la función principal quedó más corta y cada parte hace una sola cosa.
- **Verificación:** Pasaron las 17 pruebas y el ejemplo del docstring con `python -m doctest pedidos/sugerido.py`. `git diff --stat -- tests/` salió vacío, así que no cambié ninguna prueba. Comprobé que `Counter` guarda los ceros (`Counter({'A01': 0})`), y por eso el filtro `if total > 0` sigue haciendo falta.
- **Commit relacionado:** `9d5c645` Refactor de la HU-01

### Entrada 5

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** El código del asistente solo revisa las últimas 3 visitas. Le pregunté si debía revisar todo el historial y respondió que, como las visitas viejas no se usan para el cálculo, revisarlas haría que una tienda con un dato malo de hace meses se quedara sin sugerencia.
- **Decisión:** Aceptada
- **Por qué:** Tiene sentido para el vendedor: un error viejo no debería impedir el pedido de hoy. Pero el contrato no lo decía, así que lo agregué como supuesto en el README.
- **Verificación:** Con `[{"A01": -1}, {"A01": 2}, {"A01": 2}, {"A01": 2}]` la función devuelve `{"A01": 2}` sin error, como dice ahora el contrato.
- **Commit relacionado:** el de esta bitácora

## Resumen

| Decisión | Cantidad |
|---|---|
| Aceptadas | 3 |
| Aceptadas con cambios | 1 |
| Rechazadas | 1 |

## Errores que atraparon las pruebas

**Los cuatro casos que encontré probando a mano.** Las 11 pruebas del inicio pasaban con la primera versión, pero no revisaban qué tipo de dato llegaba. Con 2.5 pacas la función sugería 3, y con `True` sugería 1, sin avisar. Para la app eso es grave, porque una cantidad mal escrita llegaría a bodega como si fuera buena. A cada caso le escribí primero su prueba, la vi fallar y después corregí el código (entradas 2 y 3). No modifiqué ninguna prueba para que pasara.

## Reflexión final

El asistente me ayudó más a escribir las pruebas desde el contrato y a ordenar el código en el refactor. Pero que las 11 pruebas pasaran no quería decir que la función estuviera bien: los errores aparecieron cuando probé a mano cosas raras, como 2.5 pacas o `True`. También aprendí que la solución más obvia no siempre sirve: con `isinstance`, `True` seguía pasando como número. En la próxima funcionalidad escribiría desde el principio pruebas con datos de tipo equivocado, porque en la app las cantidades las escribe una persona en un celular, o salen de un mensaje de WhatsApp.
