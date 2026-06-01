"""
Servidor HTTP minimalista para servir portal.html en Railway.
Sin dependencias externas — solo librería estándar de Python.
"""
import os
import http.server
import socketserver

PORT = int(os.environ.get("PORT", 8080))
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def do_GET(self):
        # Redirigir raíz y rutas desconocidas a portal.html
        if self.path == "/" or self.path == "":
            self.path = "/portal.html"
        super().do_GET()

    def log_message(self, format, *args):
        print(f"[{self.address_string()}] {format % args}")

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Portal Oportunidades corriendo en puerto {PORT}")
        httpd.serve_forever()
