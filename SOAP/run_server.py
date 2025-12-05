# run_server.py
from wsgiref.simple_server import make_server
from soap.server.soap_app import wsgi_application  # Importamos la aplicación WSGI


def cors_wsgi_application(environ, start_response):
    """Wraps the Spyne WSGI app to answer CORS preflight and add headers."""

    # Responder preflight de navegadores
    if environ.get("REQUEST_METHOD", "").upper() == "OPTIONS":
        headers = [
            ("Access-Control-Allow-Origin", "*"),
            ("Access-Control-Allow-Headers", "Content-Type"),
            ("Access-Control-Allow-Methods", "POST, GET, OPTIONS"),
        ]
        start_response("200 OK", headers)
        return [b""]

    def custom_start_response(status, headers, exc_info=None):
        # Agrega encabezados CORS a las respuestas normales
        headers.append(("Access-Control-Allow-Origin", "*"))
        headers.append(("Access-Control-Allow-Headers", "Content-Type"))
        headers.append(("Access-Control-Allow-Methods", "POST, GET, OPTIONS"))
        return start_response(status, headers, exc_info)

    return wsgi_application(environ, custom_start_response)

if __name__ == '__main__':
    host = '127.0.0.1' 
    port = 8000 

    print(f"Iniciando servidor en http://{host}:{port}")
    # Mensaje crucial que indica la URL del contrato WSDL [cite: 369, 370]
    print(f"WSDL disponible en: http://{host}:{port}/?wsdl") 

    server = make_server(host, port, cors_wsgi_application)  # Creamos el servidor WSGI con CORS
    server.serve_forever() # Inicia el servidor [cite: 379]