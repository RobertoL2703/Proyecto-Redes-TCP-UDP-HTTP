from http.server import HTTPServer, BaseHTTPRequestHandler

class MiServidor(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        pagina = """
        <html>
        <head>
            <title>Sistema de Mensajeria</title>
        </head>
        <body>
            <h1>Sistema de Mensajeria</h1>
            <h2>Estado del servidor: ACTIVO</h2>
            <p>La red funciona correctamente.</p>
            <p>Protocolo: HTTP</p>
        </body>
        </html>
        """

        self.wfile.write(pagina.encode("utf-8"))

servidor = HTTPServer(("127.0.0.1", 8080), MiServidor)

print("Servidor HTTP iniciado...")
print("Abre el navegador en http://127.0.0.1:8000")

servidor.serve_forever()