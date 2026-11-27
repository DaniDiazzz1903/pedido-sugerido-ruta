"""Demo local de la HU-01: una página para ver y probar el pedido sugerido.

Uso: python -m pedidos.servidor   (abre http://127.0.0.1:8000 en el navegador)

Solo usa la librería estándar de Python. Las tiendas viven en memoria (todavía no hay
base de datos), así que las visitas que se registran se pierden al cerrar el servidor.
"""
import copy
import json
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from pedidos.cli import NADA_QUE_SUGERIR, SIN_HISTORIAL, _sin_repetidos
from pedidos.sugerido import sugerir_pedido

HOST = "127.0.0.1"  # solo este computador: la demo no se publica en la red
PUERTO = 8000
LIMITE_CUERPO = 10_000  # bytes; una visita real ocupa unos cientos
CARPETA_WEB = Path(__file__).parent / "web"
RUTA_DEMO = Path(__file__).parent.parent / "demo" / "ruta_del_dia.json"
# Lista cerrada: solo se entregan estos archivos, nunca una ruta que pida el navegador.
ARCHIVOS_WEB = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}
ERROR_JSON = "El cuerpo debe ser un JSON"


def _con_sugerencia(tienda: dict) -> dict:
    """Devuelve la tienda con su pedido sugerido y el mensaje que vería el vendedor."""
    sugerido = sugerir_pedido(tienda["visitas"])
    mensaje = None
    if sugerido is None:
        mensaje = SIN_HISTORIAL
    elif not sugerido:
        mensaje = NADA_QUE_SUGERIR
    return {**tienda, "sugerido": sugerido, "mensaje": mensaje}


def crear_servidor(tiendas: list[dict], puerto: int = PUERTO) -> ThreadingHTTPServer:
    """Crea el servidor de la demo con su propia copia de las tiendas.

    Args:
        tiendas: lista de tiendas con "id", "nombre" y "visitas" (de la más vieja a
            la más reciente).
        puerto: puerto local; 0 deja que el sistema escoja uno libre (para pruebas).

    Returns:
        El servidor, listo para serve_forever(). Solo escucha en 127.0.0.1.
    """
    ruta = {t["id"]: copy.deepcopy(t) for t in tiendas}

    class Manejador(BaseHTTPRequestHandler):
        def log_message(self, formato, *args):  # sin ruido en la terminal ni en pytest
            pass

        def _responder(self, codigo: int, cuerpo: bytes, tipo: str) -> None:
            self.send_response(codigo)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(cuerpo)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(cuerpo)

        def _json(self, codigo: int, datos) -> None:
            cuerpo = json.dumps(datos, ensure_ascii=False).encode()
            self._responder(codigo, cuerpo, "application/json; charset=utf-8")

        def do_GET(self):  # el nombre lo exige http.server
            if self.path == "/api/tiendas":
                self._json(200, [_con_sugerencia(t) for t in ruta.values()])
            elif self.path in ARCHIVOS_WEB:
                nombre, tipo = ARCHIVOS_WEB[self.path]
                self._responder(200, (CARPETA_WEB / nombre).read_bytes(), tipo)
            else:
                self._json(404, {"error": "No encontrado"})

        def do_POST(self):
            partes = self.path.strip("/").split("/")
            es_visitas = len(partes) == 4 and partes[::3] == ["api", "visitas"]
            if not es_visitas or partes[1] != "tiendas":
                self._json(404, {"error": "No encontrado"})
                return
            tienda = ruta.get(partes[2])
            if tienda is None:
                self._json(404, {"error": "La tienda no existe"})
                return
            try:
                largo = int(self.headers.get("Content-Length") or 0)
            except ValueError:
                self._json(400, {"error": ERROR_JSON})
                return
            if largo > LIMITE_CUERPO:
                self.rfile.read(min(largo, 10 * LIMITE_CUERPO))
                self._json(413, {"error": "La visita es demasiado grande"})
                return
            try:
                cuerpo = self.rfile.read(largo)
                visita = json.loads(cuerpo, object_pairs_hook=_sin_repetidos)
            except json.JSONDecodeError:
                self._json(400, {"error": ERROR_JSON})
                return
            except ValueError as error:  # producto repetido en la visita
                self._json(400, {"error": str(error)})
                return
            try:
                sugerir_pedido([visita])  # valida la visita con las reglas de la HU-01
            except (ValueError, TypeError) as error:
                self._json(400, {"error": str(error)})
                return
            tienda["visitas"].append(visita)
            self._json(201, _con_sugerencia(tienda))

    return ThreadingHTTPServer((HOST, puerto), Manejador)


def main() -> int:
    """Arranca la demo con la ruta inventada de demo/ruta_del_dia.json."""
    tiendas = json.loads(RUTA_DEMO.read_text(encoding="utf-8"))
    servidor = crear_servidor(tiendas)
    url = f"http://{HOST}:{servidor.server_address[1]}"
    print(f"Demo del pedido sugerido en {url}  (Ctrl + C para cerrarla)")
    webbrowser.open(url)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nDemo cerrada.")
    finally:
        servidor.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
