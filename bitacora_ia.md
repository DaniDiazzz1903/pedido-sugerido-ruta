# Bitácora de uso de IA

Proyecto: Pedido sugerido para la ruta (app de pedidos tienda a tienda)
Estudiante: Daniel Fernando Díaz
Funcionalidad: HU-01 Ver el pedido sugerido de cada tienda según sus últimas 3 visitas (semana 5), su revisión de código y seguridad (semana 6), sus pruebas por reglas (semana 7) y la entrega final
Asistente usado: Claude (Anthropic), modo chat y agente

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

### Entrada 6 (semana 6): el agente configura ruff en su propia rama

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un agente de código que trabaja en un proyecto de Python 3.12.
  >
  > **Tarea:** crea la rama `agente/configurar-ruff` desde `main` y, solo en esa rama: 1) agrega `pyproject.toml` con ruff y las reglas E, F, B y S; 2) crea `requirements-dev.txt` con `-r requirements.txt`, ruff y pip-audit, con versión fijada; 3) agrega `.ruff_cache/` a `.gitignore`.
  >
  > **Restricciones:** no toques nada dentro de `pedidos/` ni de `tests/`. Si una regla no tiene sentido en las pruebas, dime cuál y por qué en vez de apagarla para todo el proyecto. Al terminar, haz un solo commit y muéstrame la salida de `ruff check .` y de `pytest`.

  El agente hizo el commit en su rama, desactivó S101 (`assert`) solo para `tests/` y mostró `ruff check .` sin avisos y las 17 pruebas en verde.
- **Decisión:** Aceptada
- **Por qué:** Hizo solo lo que le pedí y explicó la única regla que apagó, que solo aplica a las pruebas.
- **Verificación:** `git diff main agente/configurar-ruff --stat` mostró 3 archivos, ninguno de `pedidos/` ni de `tests/`. Revisé que el largo de línea fuera el normal (88) y no uno más alto que escondiera avisos. Corrí `ruff check .` y `pytest` yo mismo antes de integrar con `--no-ff`.
- **Commit relacionado:** `0d86b1f` (rama del agente) y `8c818c0` (integración)

### Entrada 7 (semana 6): segunda revisión con IA

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un revisor de código con experiencia en seguridad y calidad en Python.
  >
  > **Contexto:** este es `pedidos/sugerido.py` de mi proyecto final (commit `8c818c0`). La función `sugerir_pedido` recibe el historial de visitas de una tienda y sugiere cuánto pedir de cada producto; ese pedido después lo confirma el vendedor y llega a bodega. Te pego también el contrato y las pruebas.
  >
  > **Tarea:** revisa el código con estos criterios: validación de entradas, corrección (resultados equivocados), información expuesta, rendimiento, legibilidad y que los docstrings coincidan con el código.
  >
  > **Formato:** una tabla con la línea, el problema, el criterio, la severidad (alta, media o baja) y la corrección sugerida. Separa en dos tablas los problemas que estás seguro de que existen y las sospechas que tendría que comprobar yo. No reescribas el archivo.

  El asistente devolvió 2 problemas seguros y 5 sospechas. Su respuesta está copiada tal cual en `docs/revision_ia_semana6.md`.
- **Decisión:** Aceptada con cambios
- **Por qué:** Comprobé cada punto ejecutando el código. Cuatro fueron reales y tres falsos positivos: el historial largo (un millón de visitas tarda 0,0001 s), el mensaje de error (no lleva datos del tendero) y que `Counter` cambiara el historial (no lo cambia). El de las cantidades sin máximo es real, pero no lo corregí aquí: un pedido grande puede ser real, y el aviso le toca a la HU-07. La IA no vio que faltaba el `.env.example` (entrada 9).
- **Verificación:** El detalle de cómo verifiqué cada punto está en la sección 3 de `revision_seguridad.md`.
- **Commit relacionado:** `913d59e` (respuesta de la IA) y los de las entradas 8 y 9

### Entrada 8 (semana 6): corrección de H-01, H-02 y H-03

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Para cada hallazgo real, uno por uno: escribe primero una prueba que lo demuestre, muéstrame que falla y después corrige `sugerido.py` sin cambiar las pruebas que ya existen. Un commit por hallazgo». Las correcciones fueron: exigir que el código del producto sea un texto con contenido (H-01), comparar los códigos sin espacios y en mayúsculas (H-02) y redondear hacia arriba con división entera en vez de decimales (H-03).
- **Decisión:** Aceptada
- **Por qué:** Cada corrección arregla solo su caso, y las 17 pruebas de la semana 5 siguieron pasando sin tocarlas.
- **Verificación:** Vi cada prueba nueva en rojo antes de corregir. Después de cada corrección corrí `pytest` y `ruff check .`. En H-01 me equivoqué: hice el commit aunque ruff marcaba una línea del docstring de 92 caracteres. Lo vi al corregir H-02 y la acorté en ese commit (H-05 del informe). Desde ahí corro ruff antes de cada commit.
- **Commit relacionado:** `d11d0f3`, `e7efb83` y `9263677`

### Entrada 9 (semana 6): el `.env.example` que la IA no vio

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Agrega un `.env.example` con las variables que va a usar la app (la clave de la IA y la conexión a la base de datos), sin ningún valor, y una prueba que falle si alguien le pone un valor o si `.env` sale del `.gitignore`».
- **Decisión:** Aceptada
- **Por qué:** Lo encontré yo siguiendo la lista de revisión: el punto de secretos pide que exista `.env.example`. La IA no lo vio porque solo le pasé `sugerido.py`.
- **Verificación:** La prueba falló antes de crear el archivo y pasó después. Revisé a mano que las dos variables quedaran vacías.
- **Commit relacionado:** `39f208a`

### Entrada 10 (semana 6): refactor

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «La validación y la suma hacen cada una su propio `strip()` sobre el código del producto. Saca esa regla a una función con nombre, sin cambiar lo que hace».
- **Decisión:** Aceptada
- **Por qué:** Si mañana cambia la regla (por ejemplo, quitar tildes), se cambia en un solo lugar y la validación y la suma no se pueden desincronizar.
- **Verificación:** Pasaron las 25 pruebas que había en ese momento, sin cambiarlas, y `ruff check .` quedó sin avisos.
- **Commit relacionado:** `dec0919`

### Entrada 11 (semana 6): README, comando y docstrings

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Escribe el borrador del README con las ocho secciones de la semana: qué es, requisitos, instalación, ejecución, pruebas, estructura, uso de IA, y autor y licencia, en lenguaje sencillo. Después compara los docstrings de `sugerido.py` con lo que hace el código ahora y dime cuáles quedaron desactualizados».
- **Decisión:** Aceptada con cambios
- **Por qué:** La sección «Ejecución» no tenía nada real que mostrar, porque la función solo se usaba desde las pruebas. Por eso agregué el comando `python -m pedidos historial.json`, con 5 pruebas escritas primero y un historial de ejemplo inventado en `demo/`. El contrato largo de la semana 5 lo pasé a `docs/contrato_hu01.md`. De los docstrings, el de `sugerir_pedido` no decía que los códigos se comparan sin espacios y en mayúsculas, y lo actualicé con H-02.
- **Verificación:** Cloné el repositorio en una carpeta limpia y corrí todos los comandos del README: el entorno, `pip install`, `pytest` (30 pruebas), `python -m pedidos demo/dona_rosa.json`, `ruff check .` y `pip-audit`. Todos funcionaron. También corrí `python -m doctest pedidos/sugerido.py`.
- **Commit relacionado:** `d7d9291` y `fa44b77`

### Entrada 12 (semana 7): casos de prueba a partir de las reglas

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un tester de software que diseña pruebas a partir de reglas, sin mirar el código.
  >
  > **Contexto:** te doy el contrato de la HU-01 (`docs/contrato_hu01.md`): qué código de producto es válido, qué cantidad es válida, cómo se calcula la sugerencia y cómo responde el comando `python -m pedidos`.
  >
  > **Tarea:** propón casos de prueba con particiones de equivalencia (válidas e inválidas), valores límite (el último valor que sirve y el primero que no) y una tabla de decisión para las reglas que combinan condiciones.
  >
  > **Formato:** una tabla por regla con técnica, caso, entrada y resultado esperado, y para cada esperado la parte del contrato de donde sale. Al final, una lista de lo que el contrato no deja claro.

  El asistente propuso las particiones y los límites de las cuatro reglas, dos tablas de decisión y una lista de dudas.
- **Decisión:** Aceptada con cambios
- **Por qué:** Para los límites del número de visitas proponía historiales con la misma cantidad en todas las visitas, y así usar 2, 3 o 4 visitas da el mismo resultado. Los cambié por números distintos (L7 a L9). Al escribir a mano el esperado de cada caso aparecieron dos que no coincidían con el código: el comando quedaba en blanco cuando todo estaba en 0, y un producto repetido en el JSON perdía una cantidad (entrada 14).
- **Verificación:** Saqué cada resultado esperado del contrato sin correr el código. Después corrí cada caso, y solo esos dos no coincidieron. Las tablas y las ambigüedades están en la sección 1 de `registro_pruebas.md`.
- **Commit relacionado:** `3ad68c7` Pruebas de la semana 7 revisadas

### Entrada 13 (semana 7): el borrador de las pruebas

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un tester de Python que usa pytest.
  >
  > **Contexto:** estas son las cuatro reglas de la HU-01 y mi tabla de casos revisada (particiones, límites y tablas de decisión).
  >
  > **Tarea:** escribe las pruebas en `tests/test_reglas_semana7.py`.
  >
  > **Formato y restricciones:** usa `@pytest.mark.parametrize` con un comentario por fila que diga qué caso cubre, `pytest.raises` con el tipo de error y resultados esperados fijos que salgan de la regla, no del código. Usa `tmp_path` para los archivos del comando. No cambies nada de `pedidos/`.

  El asistente entregó 15 pruebas, y todas pasaban. Las guardé tal cual en `docs/borrador_ia/`.
- **Decisión:** Aceptada con cambios
- **Por qué:** Que pasaran no quería decir que sirvieran. Corregí 5 pruebas: usaba `pytest.raises(Exception)`, que pasa con cualquier error; `assert not`, que también pasa con `{}`; `"A01" in resultado`, que no mira la cantidad; y `!= 0` en el comando. Descarté 2: una probaba una función privada y otra estaba repetida de la semana 6. Conservé 1. El detalle está en la sección 2 de `registro_pruebas.md`.
- **Verificación:** Corrí el borrador contra los 12 errores de la sección 3 y 5 pasaron sin que ninguna prueba fallara, entre ellos usar 2 visitas en vez de 3 y devolver `{}` en vez de `None`. Con mis pruebas, los 12 fallan.
- **Commit relacionado:** `4e19885` (borrador) y `3ad68c7` (pruebas revisadas)

### Entrada 14 (semana 7): corrección de los dos defectos

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Para cada defecto que encontró la tabla de casos, uno por uno: escribe primero la prueba, muéstrame que falla y después corrige el código sin cambiar las pruebas que ya existen. Un commit por defecto». Las correcciones fueron: mostrar «No hay productos para sugerir» cuando la sugerencia queda vacía (D-01), y leer el JSON con `object_pairs_hook` para avisar «Producto repetido en una visita» en vez de quedarse en silencio con el último valor (D-02).
- **Decisión:** Aceptada
- **Por qué:** Cada corrección arregla solo su caso. D-02 era el más grave: una cantidad del tendero se perdía sin que nadie se diera cuenta.
- **Verificación:** Vi las dos pruebas en rojo antes de corregir. Pasaron todas las pruebas anteriores sin tocarlas, y `ruff check .` quedó sin avisos. Actualicé el docstring del comando y el contrato.
- **Commit relacionado:** `dfa4940` y `76d6e19`

### Entrada 15 (semana 7): datos sintéticos de las tiendas

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Genera los historiales de pedidos de cinco tiendas inventadas de una ruta en Neiva, con productos de un catálogo de víveres de prueba (arroz, aceite, leche y galletas). Ninguna tienda ni persona puede ser real y no pongas celulares, direcciones ni cartera. Incluye casos difíciles: una tienda nueva sin visitas, un producto que se dejó de pedir hace tiempo, códigos escritos con espacios y minúsculas, un producto en 0, nombres con ñ y tildes y un pico de compra de diciembre».
- **Decisión:** Aceptada con cambios
- **Por qué:** El asistente puso los historiales en una variable fija, y la cambié por una función que entrega un diccionario nuevo cada vez, para que una prueba no dañe los datos de otra. El pico de diciembre (2, 30 y 2 pacas) mostró algo que no esperaba: la regla le sugiere 12 pacas a una tienda que normalmente lleva 2. Lo dejé como ambigüedad para el cliente.
- **Verificación:** Escribí a mano el resultado esperado de las cinco tiendas antes de correr la prueba, y coincidió. Revisé que no hubiera nombres reales ni datos personales.
- **Commit relacionado:** `3ad68c7` Pruebas de la semana 7 revisadas

### Entrada 16 (semana 7): romper el código a propósito

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Le pedí al agente que metiera 12 errores en `sugerido.py` y `cli.py`, uno a la vez, que corriera las pruebas después de cada uno y que lo deshiciera con `git restore`. Lo hizo tres veces: con las pruebas de la semana 6, con el borrador de la IA y con las pruebas de la semana 7.
- **Decisión:** Aceptada
- **Por qué:** Con las pruebas de la semana 6, 3 de los 12 errores pasaban sin que nada fallara, entre ellos aceptar la cantidad -1: mis pruebas viejas usaban -2 y no el límite exacto. Con el borrador de la IA pasaban 5. Con las de la semana 7, ninguno.
- **Verificación:** Después de cada error, `git status` quedó limpio. Corrí todo con `PYTHONDONTWRITEBYTECODE=1` para que Python no usara una copia guardada del código dañado. La tabla está en la sección 3 de `registro_pruebas.md`.
- **Commit relacionado:** el de este registro

### Entrada 17 (entrega final): informe y diapositivas

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** en la misma conversación con Claude donde estaban los archivos de las semanas 1 a 7, la tarea de la semana 10 (`Proyecto_integrador.pdf`) y la plantilla `informe_final_integrador.md`, el pedido fue: «sigue con el trabajo final». El asistente ordenó `docs/` con los documentos de las semanas 1 a 4, redactó el informe y las 8 diapositivas con las cifras de mis documentos y armó las capturas de la terminal.
- **Decisión:** Aceptada con cambios
- **Por qué:** En la diapositiva del caso 1 decía «Al cliente le faltaba el "casi"», y era al revés: a la cita de la IA le faltaba esa palabra, el cliente sí la dijo. El título de la diapositiva 3 se montaba sobre las tarjetas. Lo corregí en los dos casos.
- **Verificación:** Un programa revisó los 79 enlaces del informe contra el repositorio (archivos, carpetas y commits), y ninguno quedó roto. Volví a correr cada cifra: `pytest` (72 pruebas), la cobertura con pytest-cov (100 % en `sugerido.py` y `cli.py`; `__main__.py` queda en 0 % porque solo llama a `cli.main`), `ruff check .`, `pip-audit`, `verificar_citas.py` (2 y 0) y `revisar_diagrama.py` (8, 7 y 0). La tabla de errores sembrados la copié de `registro_pruebas.md`, sin recalcularla con otra versión.
- **Commit relacionado:** el de la entrega final

### Entrada 18 (entrega final): demo local en el navegador

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** en la misma conversación, el pedido fue que la demo fuera visual y no solo un comando en la terminal. El asistente escribió primero las pruebas de la API (en rojo) y después `pedidos/servidor.py`, con la librería estándar de Python, y la página en `pedidos/web/`: las tiendas de la ruta, su pedido sugerido, sus visitas y un formulario para registrar la visita de hoy.
- **Decisión:** Aceptada con cambios
- **Por qué:** La primera versión de las pruebas usaba `urllib`, y ruff marcó S310 (abrir URL que podrían ser `file:`) y una línea larga. La cambié por `http.client` antes del commit, para no repetir lo de H-05. Las pruebas tardaban 8 segundos porque el servidor revisaba si debía cerrarse cada medio segundo; con 0,05 s bajaron a menos de 1. Además, el servidor solo escucha en 127.0.0.1, rechaza cuerpos de más de 10 KB y solo entrega la página y su `app.js`, nunca otra ruta que pida el navegador.
- **Verificación:** Las 16 pruebas de la API pasaron después de verlas en rojo, y las 72 anteriores siguieron pasando sin tocarlas. Abrí la página en un navegador real y probé a mano: Doña Rosa sugiere A01: 3, C02: 1, L01: 2 y G01: 1; La 18 muestra «Tienda sin historial»; San Andrés sugiere 12 (el pico de diciembre); una cantidad de -1 y un producto repetido salen en rojo y no se guardan; y al guardar A01: 9 y « g01 »: 2 en Doña Rosa, el arroz pasa a 5, como da la cuenta a mano con las últimas 3 visitas (2 + 4 + 9 = 15, entre 3). La consola del navegador no mostró errores.
- **Commit relacionado:** `0f730d2` (pruebas en rojo) y `c151f59` (servidor y página)

## Resumen

| Decisión | Semana 5 | Semana 6 | Semana 7 | Final | Total |
|---|---|---|---|---|---|
| Aceptadas | 3 | 4 | 2 | 0 | 9 |
| Aceptadas con cambios | 1 | 2 | 3 | 2 | 8 |
| Rechazadas | 1 | 0 | 0 | 0 | 1 |

## Errores que atraparon las pruebas

**Los cuatro casos que encontré probando a mano.** Las 11 pruebas del inicio pasaban con la primera versión, pero no revisaban qué tipo de dato llegaba. Con 2.5 pacas la función sugería 3, y con `True` sugería 1, sin avisar. Para la app eso es grave, porque una cantidad mal escrita llegaría a bodega como si fuera buena. A cada caso le escribí primero su prueba, la vi fallar y después corregí el código (entradas 2 y 3). No modifiqué ninguna prueba para que pasara.

**En la semana 6, las pruebas de abuso.** Ninguna de las 17 pruebas de la semana 5 usaba códigos de producto raros, así que el código aceptaba `None` como producto y contaba «A01» y « a01 » como dos productos distintos. Con eso, la sugerencia salía a la mitad de lo normal. Las pruebas nuevas lo mostraron antes de corregir, y ahora protegen esos casos.

**En la semana 7, la tabla de casos y los errores sembrados.** Escribir a mano el resultado esperado de cada caso destapó dos defectos del comando que ninguna prueba veía: la pantalla en blanco cuando no había nada que sugerir y la cantidad que se perdía con un producto repetido. Romper el código a propósito mostró que mis pruebas de la semana 6 no veían la cantidad -1, porque usaban -2, y que el borrador de la IA, con sus 15 pruebas en verde, dejaba pasar 5 de 12 errores.

## Reflexión final

El asistente me ayudó más a escribir las pruebas desde el contrato y a ordenar el código en el refactor. Pero que las 11 pruebas pasaran no quería decir que la función estuviera bien: los errores aparecieron cuando probé a mano cosas raras, como 2.5 pacas o `True`. También aprendí que la solución más obvia no siempre sirve: con `isinstance`, `True` seguía pasando como número. En la próxima funcionalidad escribiría desde el principio pruebas con datos de tipo equivocado, porque en la app las cantidades las escribe una persona en un celular, o salen de un mensaje de WhatsApp.

En la semana 6 aprendí que una revisión con IA hay que comprobarla línea por línea: de 7 hallazgos, 3 eran falsos, y si los hubiera corregido todos habría cambiado código que estaba bien. También vi que no todo hallazgo real se corrige en el mismo lugar: la cantidad sin máximo es un problema, pero rechazar un pedido grande sería peor, y la solución es un aviso en otra historia. Y me equivoqué yo: subí un commit con un aviso de ruff. Desde ahí corro el linter antes de cada commit.

En la semana 7 aprendí que una prueba sirve si falla cuando el código está mal, y la única forma de saberlo es romper el código de verdad. Las 15 pruebas del borrador estaban en verde y aun así no veían que la función usara 2 visitas en vez de 3, porque todos sus ejemplos tenían la misma cantidad en cada visita. También aprendí a buscar el valor límite exacto: probar con -2 no es lo mismo que probar con -1.
