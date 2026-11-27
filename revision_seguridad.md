# Informe de revisión de código y seguridad

Proyecto: Pedido sugerido para la ruta (HU-01)
Estudiante: Daniel Fernando Díaz
Fecha: 2026-11-27
Commit revisado: `8c818c0` (la semana 5 con ruff ya configurado, antes de las correcciones)

## 1. Herramientas y criterios

- **Linter:** ruff 0.16.9 con las reglas E, F, B y S. Configuración en `pyproject.toml`, con el largo de línea normal (88).
- **Auditoría de dependencias:** pip-audit 2.10.1. Resultado: sin vulnerabilidades conocidas.
- **Lista de revisión:** la de la semana 6 (corrección y pruebas, diseño y legibilidad, seguridad).
- **Revisión con IA:** Claude (Anthropic) con el prompt de revisión de la semana (sección 3).

### Puntos de seguridad revisados

| Punto | ¿Aplica? | Resultado |
|---|---|---|
| Inyección | No todavía. La función solo hace cálculos con lo que recibe; no arma consultas ni ejecuta nada. Cuando exista la API (ADR-001), las consultas a PostgreSQL deben ir con parámetros. | Sin hallazgos |
| Secretos | Sí. Busqué claves en todo el historial con `git log -p` y revisé `.gitignore`. La app va a usar una clave de IA y una conexión a la base de datos. | Faltaba `.env.example` (H-04) |
| Contraseñas | No. Esta parte no tiene usuarios ni guarda contraseñas. Cuando haya inicio de sesión, irán con bcrypt o argon2. | Sin hallazgos |
| Control de acceso | No todavía. La función no sabe quién la llama. La regla de que cada vendedor vea solo su ruta (RNF-02, HU-06) va en la API. | Pendiente (sección 4) |
| Dependencias | Sí. Solo pytest para correr; ruff y pip-audit aparte, en `requirements-dev.txt`. Las tres con versión fijada y probadas en una carpeta limpia. | Sin vulnerabilidades |

## 2. Tabla de hallazgos

Las líneas son de `pedidos/sugerido.py` en el commit revisado. Cada corrección tiene su prueba nueva, y no se modificó ninguna prueba de la semana 5.

| Id | Archivo y línea | Problema | Categoría | Severidad | Corrección | Commit |
|---|---|---|---|---|---|---|
| H-01 | sugerido.py:19-22 | Un código de producto `None`, `101` o vacío se aceptaba y salía en la sugerencia | Validación de entradas (CWE-20) | Media | El código debe ser un texto con contenido; si no, `ValueError` | `d11d0f3` |
| H-02 | sugerido.py:19 y 54 | `" a01 "` y `"A01"` se contaban como productos distintos: con `[{" A01 ": 2}, {"A01": 2}]` sugería 1 y 1 en vez de 2 | Error de lógica | Media | Comparar el código sin espacios y en mayúsculas | `e7efb83` |
| H-03 | sugerido.py:56 | Con un total de `3 * 10**17 + 1` sugería `10**17` y no `10**17 + 1`, porque la división usaba decimales (float) | Error de lógica | Baja | División entera redondeando hacia arriba | `9263677` |
| H-04 | raíz del repositorio | Faltaba `.env.example`: quien clone no sabe qué variables necesita y puede pegar la clave en el código | A05 Configuración insegura | Baja | `.env.example` sin valores y prueba que lo revisa | `39f208a` |
| H-05 | sugerido.py:11 (después de H-01) | Al corregir H-01 dejé una línea del docstring de 92 caracteres (E501) y la subí así | Estilo | Baja | La acorté en el commit siguiente | `e7efb83` |

**Severidad:** alta (permite acceder o cambiar datos sin permiso, o expone secretos), media (error probable o riesgo con condiciones), baja (estilo o mantenibilidad).

Además hubo un refactor (`dec0919`), que deja en una sola función la regla para comparar códigos, y un comando nuevo, `python -m pedidos` (`d7d9291`). Al final: 30 pruebas en verde y ruff sin avisos.

### Avisos del linter no corregidos

| Regla | Archivo y línea | Por qué se mantiene |
|---|---|---|
| S101 | tests/ (los `assert`) | `assert` es la forma normal de comprobar en pytest. Solo se apaga en `tests/`; en el código real, `python -O` quitaría los `assert`. |

## 3. Revisión con IA

**Prompt usado:** está completo en la entrada 7 de la bitácora. Le pedí revisar con los criterios de la semana y separar en dos tablas los problemas seguros y las sospechas, con línea y severidad. La respuesta está tal cual en `docs/revision_ia_semana6.md`.

| Hallazgo de la IA | ¿Real o falso positivo? | Cómo lo verifiqué |
|---|---|---|
| 1. El código del producto no se valida | Real (H-01) | `sugerir_pedido([{None: 3}])` devolvió `{None: 3}` |
| 2. El mismo producto con espacios se cuenta aparte | Real (H-02) | `[{" A01 ": 2}, {"A01": 2}]` dio `{" A01 ": 1, "A01": 1}` |
| 3. No hay máximo para la cantidad | Real, pendiente | `[{"A01": 10**9}]` sugirió mil millones de pacas. Se resuelve en la HU-07 (aviso de cantidad fuera de lo normal), no aquí (sección 4) |
| 4. Un historial muy largo sería lento | Falso positivo | Con un millón de visitas tardó 0,0001 s, porque solo se toman las últimas 3 |
| 5. El mensaje de error expone datos | Falso positivo | El mensaje solo lleva el código del producto y la cantidad; en una visita no hay datos del tendero |
| 6. `Counter.update` cambia el historial | Falso positivo | Comparé el historial antes y después de llamar la función: quedó igual |
| 7. La división con float pierde precisión | Real (H-03) | Con `3 * 10**17 + 1`, `math.ceil(total / 3)` dio `10**17` y la división entera dio `10**17 + 1` |

Cuatro de los siete hallazgos fueron reales y tres fueron falsos positivos. El 7 es real, pero solo pasa con cantidades absurdas. Lo corregí igual, porque la corrección es sencilla y el contrato promete redondear hacia arriba siempre.

**Lo que la IA no encontró:** que faltaba el `.env.example` (H-04). Solo le pasé `sugerido.py`, y el problema estaba en el repositorio, no en el código. Lo encontré siguiendo la lista de revisión.

## 4. Pendientes

| Pendiente | Por qué no se corrigió todavía | Plan |
|---|---|---|
| Hallazgo 3 de la IA: no hay máximo para la cantidad | Un pedido grande puede ser real (una tienda que se surte para diciembre). Rechazarlo aquí sería un error; lo correcto es avisarle al vendedor | HU-07: «La cantidad es 10 veces la de siempre. ¿Confirma?» antes de enviar |
| Control de acceso por ruta (RNF-02, HU-06) | La función no sabe quién la llama; esa regla va en la API | Cuando exista la API: cada endpoint revisa la ruta del vendedor, con una prueba de abuso (vendedor de la ruta 3 pidiendo una tienda de la ruta 1) |

**Claves expuestas:** Ninguna. La búsqueda en el historial con `git log -p` no encontró claves, y los datos de las pruebas son inventados.
