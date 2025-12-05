# soap/server/alumno_model.py
from sqlalchemy import Column, Integer, String, Date, CHAR, BigInteger
from soap.config.database import Base # Importamos la Base compartida

# Clase que representa la tabla ALUMNOS
class Alumno(Base):
    __tablename__ = 'ALUMNOS' 

    # PK: Matrícula del Alumno (BigInteger si las matrículas son largas)
    id_alumno = Column(BigInteger, primary_key=True, autoincrement=True)

    # Campos de datos
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    fecha_nacimiento = Column(Date, nullable=False)
    genero = Column(CHAR(1), nullable=False)