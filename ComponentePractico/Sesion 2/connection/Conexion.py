import os
import sqlite3
class Conexion:
    #Constructor
    def __init__(self, nombre_bd = "facturacion"):
        #Obtener la rura de la carpeta principal del proyecto
        ruta_raiz = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..")
        )
        self.ruta_bd = os.path.join(ruta_raiz, nombre_bd)
        self.crear_tabla()
    #Metodo conectar: Encargado de abrir y devolver la conexion
    def conectar(self):
        return sqlite3.connect(self.ruta_bd)
    #Metodo Crear Tabla: Es el encargado de crear la estructura de la tabla cliente
    def crear_tabla(self):
        #Abrir la conexion 
        conn = self.conectar()
        cursor = conn.cursor()
        #Ejecutamos la consulta SQL para crear la tabla cliente en la base de datos facturacion
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes(
                cedula TEXT PRIMARY KEY, 
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                correo TEXT,
                telefono TEXT
            )    
        """)
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()