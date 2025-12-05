# config/database.py
# Importamos create_engine, que permite crear el motor de conexión hacia la base de datos
from sqlalchemy import create_engine

# Importamos sessionmaker, que se encarga de crear sesiones para interactuar con la BD
from sqlalchemy.orm import sessionmaker

# Importamos declarative_base, que sirve como clase base para definir nuestros modelos (tablas)
from sqlalchemy.ext.declarative import declarative_base

# Importamos la configuración de conexión definida en db_config.py
from .db_config import DB_CONFIG

# --------------------------------------------------------------
# 1) Construimos la URL de conexión a la base de datos MySQL
# --------------------------------------------------------------
# Se forma una cadena con el formato que SQLAlchemy necesita:
# "mysql+mysqlconnector://usuario:contraseña@host/nombre_bd"
SQLALCHEMY_DATABASE_URL = (
 f"mysql+mysqlconnector://{DB_CONFIG['user']}:{DB_CONFIG['password']}"
 f"@{DB_CONFIG['host']}/{DB_CONFIG['database']}"
)
# --------------------------------------------------------------
# 2) Creamos el engine (motor de conexión)
# --------------------------------------------------------------
# El 'engine' administra las conexiones y se comunica realmente
# con MySQL usando el driver mysqlconnector.
# pool_pre_ping=True evita errores si la conexión se queda inactiva.
engine = create_engine(
 SQLALCHEMY_DATABASE_URL,
 pool_pre_ping=True, # Verifica que la conexión esté viva antes de usarla
)
# --------------------------------------------------------------
# 3) Creamos la clase "SessionLocal"
# --------------------------------------------------------------
# sessionmaker genera objetos sesión que permiten consultar o modificar la BD.
# autocommit=False -> tú decides cuándo hacer commit()
# autoflush=False -> evita enviar datos automáticamente sin pedirlo
SessionLocal = sessionmaker(
 autocommit=False,
 autoflush=False,
 bind=engine, # Se asocia al engine creado anteriormente
)
# --------------------------------------------------------------
# 4) Creamos la clase Base para los modelos
# --------------------------------------------------------------
# Todos los modelos SQLAlchemy heredarán de esta clase.
# Esto permite que SQLAlchemy registre automáticamente las tablas
# y sepa cómo mapear las clases a la base de datos.
Base = declarative_base()
