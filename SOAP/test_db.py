from soap.config.database import engine
from sqlalchemy import text
def main():
 try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("Conexión exitosa. Resultado:", list(result))
 except Exception as e:
    print("Error al conectar a la base de datos:", e)
if __name__ == "__main__":
 main()
