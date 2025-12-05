# soap/server/alumno_service.py
from datetime import datetime, date
from spyne import rpc, ServiceBase, Integer, Unicode, Date, ComplexModel, Fault
from sqlalchemy.exc import IntegrityError 

from .alumno_model import Alumno
from soap.config.database import SessionLocal 

# Definir un tipo ComplexModel para retornar datos de alumno
class AlumnoResponse(ComplexModel):
    __namespace__ = 'uni.uav.mx'
    id_alumno = Integer
    nombre = Unicode
    apellido = Unicode
    email = Unicode
    fecha_nacimiento = Date
    genero = Unicode

class AlumnoService(ServiceBase):
    
    # --- 1. Registrar Alumno (create_alumno) ---
    @rpc(Unicode, Unicode, Unicode, Date, Unicode, _returns=Integer)
    def create_alumno(ctx, nombre, apellido, email, fecha_nacimiento, genero):
        session = SessionLocal() 
        try:
            # Aseguramos que la fecha venga como date
            if isinstance(fecha_nacimiento, str):
                fecha_nacimiento = datetime.strptime(fecha_nacimiento, "%Y-%m-%d").date()

            nuevo_alumno = Alumno(
                nombre=nombre,
                apellido=apellido,
                email=email,
                fecha_nacimiento=fecha_nacimiento,
                genero=genero.upper()
            )
            session.add(nuevo_alumno)
            session.commit()
            session.refresh(nuevo_alumno) 
            return nuevo_alumno.id_alumno # Devuelve la matrícula (ID)
        
        except IntegrityError:
            session.rollback()
            raise Fault(faultcode='Client.Data', faultstring="Error de integridad: El email ya existe o hay otra violación.")
        
        except Exception as e:
            session.rollback()
            # Registrar mensaje en consola del servidor para depuración
            print(f"[create_alumno] Error inesperado: {e}")
            raise Fault(faultcode='Server', faultstring=f"Ocurrió un error inesperado: {e}")
            
        finally:
            session.close()


    # --- 2. Obtener Alumno por matrícula ---
    @rpc(Integer, _returns=AlumnoResponse)
    def get_alumno_by_matricula(ctx, matricula_id):
        """Consulta un alumno por su matrícula (ID)."""
        session = SessionLocal()
        try:
            alumno = session.query(Alumno).filter(Alumno.id_alumno == matricula_id).first()
            if alumno:
                return AlumnoResponse(
                    id_alumno=alumno.id_alumno,
                    nombre=alumno.nombre,
                    apellido=alumno.apellido,
                    email=alumno.email,
                    fecha_nacimiento=alumno.fecha_nacimiento,
                    genero=alumno.genero
                )
            raise Fault(faultcode='Client.Data', faultstring="Alumno no encontrado con esa matrícula.") 
        finally:
            session.close()

    # --- 3. Eliminar Alumno ---
    @rpc(Integer, _returns=Unicode)
    def eliminar_alumno_by_matricula(ctx, matricula_id):
        """Elimina un alumno por su matrícula."""
        session = SessionLocal()
        try:
            alumno = session.query(Alumno).filter(Alumno.id_alumno == matricula_id).first()
            if alumno:
                session.delete(alumno)
                session.commit()
                return "Alumno eliminado exitosamente."
            raise Fault(faultcode='Client.Data', faultstring="Alumno no encontrado con esa matrícula.")
        finally:
            session.close()
            
    # --- 4. Actualizar Alumno ---
    @rpc(Integer, Unicode, Unicode, Unicode, Date, Unicode, _returns=Unicode)
    def update_alumno_details(ctx, matricula_id, nombre, apellido, email, fecha_nacimiento, genero):
        """Actualiza todos los detalles de un alumno por su matrícula."""
        session = SessionLocal()
        try:
            alumno = session.query(Alumno).filter(Alumno.id_alumno == matricula_id).first()
            
            if alumno:
                alumno.nombre = nombre
                alumno.apellido = apellido
                alumno.email = email
                alumno.fecha_nacimiento = fecha_nacimiento
                alumno.genero = genero.upper()

                session.commit()
                return f"Alumno con matrícula {matricula_id} actualizado exitosamente."
            
            raise Fault(faultcode='Client.Data', faultstring="Alumno no encontrado.")
        
        except IntegrityError:
            session.rollback()
            raise Fault(faultcode='Client.Data', faultstring="Error de integridad: El email proporcionado ya existe.")
        
        except Exception as e:
            session.rollback()
            print(f"[update_alumno_details] Error inesperado: {e}")
            raise Fault(faultcode='Server', faultstring=f"Error inesperado al actualizar: {e}")
            
        finally:
            session.close()