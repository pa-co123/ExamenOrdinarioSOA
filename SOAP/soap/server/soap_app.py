# soap/server/soap_app.py
from spyne import Application
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication

from .alumno_service import AlumnoService, AlumnoResponse
from . import alumno_model # Importar el modelo para registrar la tabla
from soap.config.database import engine, Base # Importamos el engine y la Base

# Crea TODAS las tablas registradas en la Base (ALUMNOS) si no existen [cite: 303, 304]
Base.metadata.create_all(bind=engine) 

# Definimos la aplicación SOAP [cite: 306]
application = Application(
    [AlumnoService], # Lista de servicios [cite: 311]
    tns='uni.uav.mx', 
    in_protocol=Soap11(validator='lxml'), 
    out_protocol=Soap11()
)

# Envuelve la aplicación Spyne en una interfaz WSGI estándar [cite: 321]
wsgi_application = WsgiApplication(application)