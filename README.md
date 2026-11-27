# Pedido sugerido para la ruta

Proyecto final del Seminario de Inteligencia Artificial Aplicada al Ciclo de Vida del Software (FET).

## Qué es

Es una app para el vendedor de ruta de una distribuidora de víveres, que toma los pedidos tienda a tienda. Hoy el vendedor anota a mano lo que le pide cada tendero y se le olvidan productos que la tienda siempre lleva. Según el diseño de la semana 4, la app es una aplicación web instalable (PWA) que funciona sin señal, con una API en Python.

Lo que ya funciona es el **pedido sugerido** (historia HU-01). La función `sugerir_pedido` recibe las últimas visitas de una tienda y sugiere cuánto pedir de cada producto: el promedio de las últimas 3 visitas, redondeado hacia arriba.

| Últimas visitas de la Tienda Doña Rosa | Pedido sugerido |
|---|---|
| 3, 2 y 4 pacas de Arroz Diana (A01) | 3 pacas de A01 |
| 1, 1 y 2 pacas de Leche (L01) | 2 pacas de L01 (4 / 3 = 1,33, hacia arriba) |
| Ninguna visita (tienda nueva) | «Tienda sin historial: tome el pedido a mano» |

El contrato completo de la función, con sus casos límite, está en [docs/contrato_hu01.md](docs/contrato_hu01.md).

Los documentos de todos los módulos (propuesta, requisitos, diseño, revisión de seguridad y pruebas) están ordenados en [docs/LEEME.md](docs/LEEME.md), y el informe final del proyecto integrador en [informe_final.pdf](informe_final.pdf).

## Requisitos

- Python 3.12 o superior.
- Git, para clonar el repositorio.
- No necesita internet ni base de datos para funcionar. La única librería es pytest, para las pruebas.

## Instalación

```bash
git clone <enlace del repositorio>
cd pedido-sugerido-ruta
python -m venv .venv
.venv\Scripts\activate          # en Windows
source .venv/bin/activate       # en Linux o macOS
pip install -r requirements.txt
```

Para correr también el linter y la auditoría de dependencias:

```bash
pip install -r requirements-dev.txt
```

El archivo `.env.example` dice qué variables va a usar la app cuando tenga la API y la IA (`ANTHROPIC_API_KEY` y `DATABASE_URL`). Por ahora no hace falta llenarlas. Cuando haga falta, se copia como `.env` y los valores se escriben ahí, nunca en el código. El `.env` está en `.gitignore`.

## Ejecución

### Demo local (página web)

```bash
python -m pedidos.servidor
```

Abre sola el navegador en http://127.0.0.1:8000. En Windows también se puede dar doble clic a `DEMO.bat`. No necesita instalar nada aparte de Python.

La página muestra las cinco tiendas inventadas de `demo/ruta_del_dia.json`. Al escoger una, se ve su pedido sugerido con el nombre de cada producto y sus visitas anteriores; las que ya no cuentan salen en gris. Abajo se registra la visita de hoy: se agregan productos y cantidades, y al guardar el pedido se recalcula. Si se escribe una cantidad de -1 o 2.5, o el mismo producto dos veces, la API responde 400 y el error se ve en rojo, sin guardar nada. La tienda La 18 no tiene visitas y muestra «Tienda sin historial: tome el pedido a mano».

Las visitas viven en memoria: al cerrar el servidor (Ctrl + C) se pierden. El servidor solo escucha en este computador (127.0.0.1), acepta visitas de máximo 10 KB y solo entrega la página y su `app.js`.

La API tiene dos rutas:

| Método y ruta | Qué hace | Respuestas |
|---|---|---|
| `GET /api/tiendas` | Las tiendas con sus visitas, su pedido sugerido y el mensaje si no hay sugerencia | 200 |
| `POST /api/tiendas/{id}/visitas` | Registra una visita, por ejemplo `{"A01": 3, "L01": 2}`, y devuelve la tienda recalculada | 201; 400 dato inválido o producto repetido; 404 la tienda no existe; 413 más de 10 KB |

### Comando en la terminal

El historial de una tienda se guarda en un archivo JSON: una lista de visitas, de la más vieja a la más reciente. Hay uno de ejemplo, inventado, en `demo/dona_rosa.json`:

```bash
python -m pedidos demo/dona_rosa.json
```

Muestra:

```
A01: 3
C02: 1
L01: 2
G01: 1
```

Si la lista está vacía, muestra «Tienda sin historial: tome el pedido a mano», y si no hay nada que sugerir porque todo está en 0, muestra «No hay productos para sugerir». Si el archivo no existe o trae un dato malo (por ejemplo una cantidad negativa o un producto repetido en la misma visita), lo explica y termina con código 1. Si no se le da ningún archivo, explica cómo se usa y termina con código 2.

También se puede usar la función desde Python:

```python
from pedidos.sugerido import sugerir_pedido

sugerir_pedido([{"A01": 3}, {"A01": 2}, {"A01": 4}])   # {'A01': 3}
```

## Pruebas

```bash
pytest -v
```

Son 88 pruebas, en la carpeta `tests/`. Todos los productos, tiendas y cantidades son inventados.

- `test_sugerido.py`: las 17 pruebas de la semana 5 y las pruebas de abuso de la semana 6 (códigos de producto inválidos, el mismo producto escrito distinto y totales muy grandes).
- `test_configuracion.py`: que `.env.example` exista sin valores y que `.env` siga en `.gitignore`.
- `test_cli.py`: el comando `python -m pedidos`, con los dos defectos de la semana 7.
- `test_servidor.py`: las 16 pruebas de la API de la demo local: la página, las tiendas, registrar una visita y los errores 400, 404 y 413.
- `test_reglas_semana7.py`: 40 pruebas armadas con particiones, valores límite y tablas de decisión. Cada fila tiene un comentario con su código en [registro_pruebas.md](registro_pruebas.md).
- `datos_sinteticos.py` y `conftest.py`: historiales inventados de cinco tiendas de Neiva, que las pruebas reciben con la fixture `historiales`.

Para el linter y las dependencias (después de instalar `requirements-dev.txt`):

```bash
ruff check .
pip-audit -r requirements-dev.txt
pytest --cov=pedidos --cov-branch --cov-report=term-missing
```

La cobertura de la lógica (`sugerido.py` y `cli.py`) es del 100 % en líneas y en ramas. `servidor.py` queda en 81 %: lo que falta es arrancar el servidor y abrir el navegador (`main`), que se prueba abriendo la demo. `__main__.py` sale en 0 % porque solo llama a `cli.main` y las pruebas llaman a `main` directamente.

## Estructura

```
pedido-sugerido-ruta/
├── pedidos/
│   ├── __init__.py
│   ├── __main__.py           # permite usar: python -m pedidos historial.json
│   ├── cli.py                # lee el archivo y muestra el pedido sugerido
│   ├── servidor.py           # demo local: python -m pedidos.servidor
│   ├── sugerido.py           # la función sugerir_pedido (HU-01)
│   └── web/                  # la página de la demo (index.html y app.js)
├── tests/
│   ├── conftest.py           # fixture con los datos sintéticos
│   ├── datos_sinteticos.py   # historiales inventados de cinco tiendas
│   ├── test_cli.py
│   ├── test_configuracion.py
│   ├── test_reglas_semana7.py
│   ├── test_servidor.py
│   └── test_sugerido.py
├── demo/
│   ├── dona_rosa.json        # historial inventado para probar el comando
│   └── ruta_del_dia.json     # cinco tiendas inventadas para la demo local
├── docs/
│   ├── LEEME.md              # índice de los documentos de cada módulo
│   ├── modulos/              # PDF de las semanas 1 a 4: laboratorio, prompts, propuesta, requisitos y diseño
│   ├── verificacion_S1/ … verificacion_S4/  # código y programas con que verifiqué cada semana
│   ├── borrador_ia/          # borrador de pruebas de la IA (semana 7), sin revisar
│   ├── contrato_hu01.md      # contrato de la función, de la semana 5
│   ├── revision_ia_semana6.md  # respuesta de la IA en la revisión de la semana 6
│   └── sustentacion.pdf      # diapositivas de la sustentación final
├── DEMO.bat                  # en Windows, abre la demo local con doble clic
├── .env.example              # variables que hay que llenar, sin valores
├── .gitignore
├── bitacora_ia.md            # cómo usé la IA y qué decidí en cada paso
├── revision_seguridad.md     # informe de revisión de código y seguridad
├── registro_pruebas.md       # tabla de casos y pruebas de la IA (semana 7)
├── informe_final.md / .pdf  # informe final del proyecto integrador
├── pyproject.toml            # configuración de ruff
├── pytest.ini
├── requirements.txt          # lo necesario para correr las pruebas
├── requirements-dev.txt      # además, ruff y pip-audit
└── LICENSE
```

## Uso de IA

Usé Claude (Anthropic) como asistente, en modo chat y como agente de código. Me ayudó a escribir las pruebas, la función, la revisión de seguridad y borradores de este README y de los docstrings. Nada se aceptó sin revisarlo: cada sugerencia, lo que acepté, cambié o rechacé, y cómo lo comprobé, están en [bitacora_ia.md](bitacora_ia.md). Los hallazgos de la revisión con IA y cómo verifiqué cada uno están en [revision_seguridad.md](revision_seguridad.md).

## Autor y licencia

Daniel Fernando Díaz, estudiante del Seminario de IA de la FET, 2026.

Licencia MIT: el código se puede usar, copiar y modificar siempre que se mantenga el aviso de autoría. El texto completo está en [LICENSE](LICENSE).
