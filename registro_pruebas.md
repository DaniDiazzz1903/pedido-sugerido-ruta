# Registro de pruebas: tabla de casos y pruebas de la IA

Proyecto: Pedido sugerido para la ruta (HU-01)
Estudiante: Daniel Fernando Díaz
Fecha: 2026-11-27

Las pruebas de esta semana están en `tests/test_reglas_semana7.py`. Usé lo que pide la tarea en pytest:

- `@pytest.mark.parametrize`, con un comentario en cada fila que dice qué caso de esta tabla cubre (P de partición, L de límite, R de fila de una tabla de decisión).
- `pytest.raises` con el tipo de error y el comienzo exacto del mensaje (`match`).
- `pytest.approx` no lo necesité, porque todas las cantidades son números enteros.
- Una fixture, `historiales` en `tests/conftest.py`, que entrega los datos sintéticos de la sección 4.
- Para correrlas: `pytest -v`.

Las pruebas de las semanas 5 y 6 siguen en `tests/test_sugerido.py`, `tests/test_cli.py` y `tests/test_configuracion.py`, y no cambié ninguna. En total pasan **72 pruebas**: 30 de las semanas 5 y 6, 40 nuevas en el archivo de esta semana y 2 de los defectos que encontré (sección 1).

## 1. Tabla de casos

**El oráculo** es el contrato de la HU-01 (`docs/contrato_hu01.md`): cada resultado esperado lo saqué de ahí, sin correr el código. Cuando el contrato no decía algo, lo anoté en «Ambigüedades encontradas».

### Regla 1: el código del producto

**Regla:** el código debe ser un texto con contenido. Se compara sin espacios y en mayúsculas.

| Técnica | Caso | Entrada | Esperado |
|---|---|---|---|
| Partición válida | P1 código normal | `"A01"` | `A01` |
| Partición válida | P2 a P4 escrito distinto | `" a01 "`, `"c02\n"`, `"Ñ01"` | `A01`, `C02`, `Ñ01` |
| Partición inválida | P5 a P7 no es texto | `None`, `101`, `True` | `ValueError` «Producto no válido» |
| Límite | L1, L2 texto sin contenido | `""`, `"   "` | `ValueError` «Producto no válido» |

### Regla 2: la cantidad

**Regla:** la cantidad es un número entero de 0 en adelante. `True` y `False` no cuentan como números.

| Técnica | Caso | Entrada | Esperado |
|---|---|---|---|
| Límite | L3 el menor valor válido | `0` | Válido; el producto no aparece |
| Límite | L4 el menor valor que aparece | `1` | `{"A01": 1}` |
| Límite | L5 el primer valor que no sirve | `-1` | `ValueError` «Cantidad no válida» |
| Partición válida | P8 una cantidad grande | `1000000` | `{"A01": 1000000}` (el aviso le toca a la HU-07) |
| Partición inválida | P9 a P13 no es un entero | `2.5`, `1.0`, `False`, `"3"`, `None` | `ValueError` «Cantidad no válida» |

### Regla 3: el cálculo de la sugerencia

**Regla:** se usan las últimas 3 visitas. Un producto que falta en una visita cuenta como 0. La suma se divide entre las visitas usadas y se redondea hacia arriba.

| Técnica | Caso | Entrada | Esperado |
|---|---|---|---|
| Límite | L6 una visita | `5` | `5` |
| Límite | L7 dos visitas | `9`, `2` (11 / 2 = 5,5) | `6` |
| Límite | L8 tres visitas | `9`, `1`, `2` (12 / 3) | `4` |
| Límite | L9 cuatro visitas: la primera no cuenta | `9`, `1`, `1`, `1` | `1` |
| Límite | L10 a L12 el redondeo | totales 6, 7 y 8 en 3 visitas | `2`, `3` y `3` |
| Partición válida | P14 no cambia lo que recibe | historial con `" a01 "` | el historial queda igual |

Para L7, L8 y L9 escogí números con los que usar 2, 3 o 4 visitas da resultados distintos. Si todas las visitas tienen la misma cantidad, la prueba pasa aunque el código use un número de visitas equivocado.

**Tabla de decisión de un producto.** C1: ¿la tienda tiene visitas? C2: ¿el producto aparece en las últimas 3? C3: ¿su total es mayor que 0? El guion («-») quiere decir que esa condición no importa.

| Regla | C1 | C2 | C3 | Resultado | Entrada de la prueba |
|---|---|---|---|---|---|
| R1 | No | - | - | `None` (tienda sin historial) | `[]` |
| R2 | Sí | No | - | El producto no aparece | A02 solo en la cuarta visita hacia atrás |
| R3 | Sí | Sí | No | El producto no aparece | `[{"A01": 0}, {"A01": 0}]` |
| R4 | Sí | Sí | Sí | Aparece con su promedio hacia arriba | `3`, `2`, `4` → `3` |

### Regla 4: el comando `python -m pedidos`

**Tabla de decisión.** C1: ¿llegó exactamente un archivo? C2: ¿la ruta es un archivo? C3: ¿es un JSON bien escrito y sin productos repetidos en una visita? C4: ¿el historial cumple las reglas 1 a 3?

| Regla | C1 | C2 | C3 | C4 | Resultado | Prueba |
|---|---|---|---|---|---|---|
| R5 | No | - | - | - | Código 2 y «Uso: python -m pedidos» | Dos archivos |
| R6 | Sí | No | - | - | Código 1 y «No se encontró el archivo» | Una carpeta |
| R7 | Sí | Sí | No | - | Código 1 y «El historial no es válido» | JSON sin cerrar, y producto repetido (D-02) |
| R8 | Sí | Sí | Sí | No | Código 1 y «El historial no es válido» | Un diccionario en vez de una lista |
| R9 | Sí | Sí | Sí | Sí | Código 0 y una línea por producto | Historial de la Tienda Doña Rosa |

### Defectos que encontró la tabla

Al sacar el resultado esperado de cada caso y compararlo con lo que hacía el código, dos casos no coincidían. A cada uno le escribí primero su prueba, la vi fallar y después corregí el código en su propio commit.

| Id | Caso | Qué pasaba | Commit |
|---|---|---|---|
| D-01 | R3 llevado al comando: todo en 0 | El comando no mostraba nada: la pantalla quedaba en blanco y el vendedor no sabía si había fallado. Ahora dice «No hay productos para sugerir». | `dfa4940` |
| D-02 | R7: `{"A01": 1, "A01": 5}` en el JSON | `json.loads` se quedaba solo con el 5 y el 1 se perdía sin aviso. Ahora es un error con mensaje. | `76d6e19` |

### Ambigüedades encontradas

- **Un pico de compra infla la sugerencia.** El Granero San Andrés compró 2, 30 y 2 pacas (diciembre), y la regla le sugiere 12, cuando normalmente lleva 2. La regla es el promedio, así que la prueba espera 12, pero queda como pregunta para el cliente si conviene usar la mediana o no contar los picos.
- **El mismo producto dos veces en una visita, escrito distinto** (`{"A01": 1, "a01": 2}`, desde Python): el contrato no lo dice. Hoy se suman (3), como si el vendedor hubiera anotado dos líneas. No hice una prueba que lo deje fijo.
- **El orden en que el comando muestra los productos** no está en el contrato. Hoy sale en el orden en que aparecen en las visitas.
- **Cantidades muy grandes:** la regla no pone un máximo. El aviso de cantidad fuera de lo normal es de la HU-07, no de esta función (P8).

## 2. Pruebas de la IA descartadas o corregidas

**Prompt usado:** el de la entrada 13 de la bitácora. Le di las cuatro reglas y mi tabla de casos, y le pedí las pruebas en pytest con `parametrize` y un comentario por fila, `pytest.raises` con el tipo de error y resultados esperados que salgan de la regla.

La IA entregó 15 pruebas, y todas pasaban. El borrador está guardado tal cual en `docs/borrador_ia/test_reglas_semana7.py`. Revisé cada prueba con tres preguntas: ¿el esperado sale de la regla?, ¿fallaría si rompo el código?, ¿prueba algo que ninguna otra prueba revisa?

| Prueba generada | Decisión | Por qué | En su lugar |
|---|---|---|---|
| `test_sugerencia` (4 casos) | Corregida | Los esperados salen de la regla, pero en los 4 casos usar 2 o 3 visitas da lo mismo. Lo comprobé: con el código cambiado para usar solo 2 visitas (M1, sección 3), las 4 siguieron pasando. | L6 a L9 con números que distinguen 1, 2, 3 y 4 visitas |
| `test_varios_productos` (`"A01" in resultado`) | Corregida | Se queda corta: mira que el producto aparezca, no su cantidad | Los historiales de la tienda, que comparan el diccionario completo |
| `test_tienda_nueva` (`assert not sugerir_pedido([])`) | Corregida | `not` también pasa si la función devuelve `{}`. Lo comprobé con M10: el borrador siguió pasando, y el contrato dice `None` para que la app muestre el mensaje del escenario 2. | R1 con `is None` |
| `test_cantidad_invalida` (`pytest.raises(Exception)`) | Corregida | Pasa con cualquier error, aunque el código se caiga por otra razón. No revisa el tipo ni el mensaje. | L5 y P9 a P13 con `ValueError` y `match` |
| `test_validar_visita_acepta_una_visita_correcta` | Descartada | Prueba una función privada (`_validar_visita`), no la regla, y `is None` solo revisa que no falle | Las reglas 1 y 2 probadas a través de `sugerir_pedido` |
| `test_normalizar_codigo` | Conservada | Los esperados salen de la regla y es la función pública que se usa en todo el proyecto | Ampliada con P3, P4 y las inválidas |
| `test_cli_sin_argumentos` | Descartada | Repetida: ya existe desde la semana 6 | Nada |
| `test_cli_dos_archivos` (`!= 0`) | Corregida | Pasaría con el código 1, que es el de «archivo no existe» | R5 con `== 2`, más el mensaje de uso y que no muestre nada |
| (las que faltaban) | Agregadas por mí | No había nada con `-1` en el límite exacto de la regla 2 en mis pruebas viejas, ni pruebas de la carpeta, del JSON mal escrito, del producto repetido, de los productos en 0 ni de datos de varias tiendas | L5, R2, R3, R6 a R8, D-01, D-02 y la sección 4 |

## 3. Romper el código a propósito

Metí cada error en el código, uno a la vez. Después de cada uno corrí las pruebas y lo deshice con `git restore`. Lo hice tres veces: con las pruebas que tenía en la semana 6, con el borrador de la IA y con todas las pruebas de esta semana. Corrí todo con `PYTHONDONTWRITEBYTECODE=1`, para que Python no usara una copia guardada (`__pycache__`) del código dañado. Entre paréntesis va cuántas pruebas fallaron.

| Cambio introducido | Archivo y línea | ¿Falló alguna? Semana 6 | ¿Falló alguna? Borrador IA | ¿Falló alguna? Semana 7 |
|---|---|---|---|---|
| M1 usar las últimas 2 visitas en vez de 3 | sugerido.py:4 | Sí (1) | **No** | Sí (4) |
| M2 tomar las primeras 3 visitas en vez de las últimas | sugerido.py:58 | Sí (1) | Sí (1) | Sí (4) |
| M3 redondear hacia abajo | sugerido.py:67 | Sí (2) | Sí (1) | Sí (10) |
| M4 dividir siempre entre 3 aunque haya menos visitas | sugerido.py:64 | Sí (1) | Sí (1) | Sí (8) |
| M5 dejar en la sugerencia los productos en 0 | sugerido.py:69 | Sí (1) | **No** | Sí (5) |
| M6 aceptar `True` y `False` como cantidad | sugerido.py:28 | Sí (1) | Sí (1) | Sí (2) |
| M7 aceptar la cantidad -1 | sugerido.py:28 | **No** | Sí (1) | Sí (1) |
| M8 no pasar el código a mayúsculas | sugerido.py:11 | Sí (1) | Sí (1) | Sí (4) |
| M9 aceptar un código hecho solo de espacios | sugerido.py:25 | Sí (1) | **No** | Sí (2) |
| M10 devolver `{}` en vez de `None` sin historial | sugerido.py:57 | Sí (2) | **No** | Sí (4) |
| M11 el comando acepta dos archivos | cli.py:41 | **No** | Sí (1) | Sí (1) |
| M12 el comando revisa si la ruta existe, no si es archivo | cli.py:45 | **No** | **No** | Sí (1) |

**Resultado:** con las pruebas de la semana 6, 3 de los 12 errores pasaban sin que nada fallara. Con el borrador de la IA pasaban 5, aunque sus 15 pruebas estaban en verde. Con las pruebas de esta semana, los 12 hacen fallar al menos una prueba. El M7 muestra para qué sirve el valor límite: mis pruebas viejas usaban -2, y el límite exacto de la regla es -1.

## 4. Datos de prueba

**Origen:** son datos inventados (sintéticos). Los propuso la IA y yo los revisé y ajusté a mano. Están en `tests/datos_sinteticos.py`. La función `crear_historiales()` entrega un diccionario nuevo cada vez, y la fixture `historiales` la llama en cada prueba. Así, si una prueba cambia un historial, no daña los de las demás. Confirmo que no hay datos de personas ni de tiendas reales: los nombres son inventados y no hay celulares, direcciones ni cartera.

**Contexto local:** son los historiales de cinco tiendas inventadas de una ruta en Neiva (Las Granjas, Cándido Leguízamo, Quebracho, Altico y Santa Inés), con productos de un catálogo de prueba de víveres: arroz, aceite, leche y galletas.

**Casos difíciles incluidos:**

- Una tienda nueva, sin visitas (escenario 2 de la HU-01).
- Un producto que la tienda dejó de pedir hace 4 visitas y que ya no se debe sugerir.
- Códigos escritos de distintas formas (`" a01 "`, `"a01"`, `"g01"`) y un producto en 0.
- Una tienda con ñ y tildes en el nombre.
- Un pico de compra de diciembre (2, 30 y 2 pacas), que mostró la ambigüedad del promedio.

El resultado esperado de cada tienda lo escribí a mano en la prueba, antes de correrla, y coincidió.
