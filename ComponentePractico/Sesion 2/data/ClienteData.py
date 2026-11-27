from connection.Conexion import Conexion
from model.Cliente import Cliente
class ClienteData:
    #Constructura de la clase 
    def __init__(self):
        self.db = Conexion()
    #Guardar Clientes en SQLITE3
    def crear(self, cliente):
        #Establesco la conexion con la base de datos facturacion
        conn = self.db.conectar()
        cursor = conn.cursor()
        sql = "INSERT INTO clientes (cedula, nombre, apellido, correo, telefono) VALUES (?,?,?,?,?)"
        valores = (
            cliente.cedula,
            cliente.nombre,
            cliente.apellido,
            cliente.correo,
            cliente.telefono,            
        )
        cursor.execute(sql, valores)
        conn.commit()
        conn.close()
        
    #Consultar clientes en SQLITE3
    def consultar (self):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clientes")
        filas = cursor.fetchall()
        conn.close()
        lista_clientes = []
        #Ciclo repetitivo para recorar los datos en filas y guardarlos en el arreglo
        for f in filas:
            cliente = Cliente(f[0],f[1],f[2],f[3],f[4])
            lista_clientes.append(cliente)
        #Retornamos el arreglo con la información de los clientes
        return lista_clientes
        
                
    #Guardar Clientes en SQLITE3
    def modificar(self, cliente):
        self.cliente = cliente
    #Eliminar clientes en SQLITE3
    def eliminar(self, cliente):
        self.cliente = cliente

    
        