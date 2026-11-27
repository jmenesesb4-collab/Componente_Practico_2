import os
import sys
#Agregar la careta raiz (sesion2) al sistema para reonocer las carpetas
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
#Importar los modelos y los archivos data
from data.ClienteData import ClienteData
from model.Cliente import Cliente
#Funcion Menu para que el usuario interactue con la aplicación en Python
def menu():
    #Creo un objeto de tipo cliente data: El mismo que tiene los metodos para acceder a la tabla cliente
    datos = ClienteData()
    while True:
        print("------SISTEMA DE FACTURACION------")
        print("1.Registrar clientes")
        print("2.Consultar clientes")
        print("3.Modificar clientes")
        print("4.Eliminar clientes")
        print("5.Salir")
        opcion = int(input("Elige una opción: "))
        if opcion == 1:
            cedula = input("Cedula: ")
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            correo = input("Correo: ")
            telefono = input("Telefono: ")
            #Creo un objeto de tipo cliente
            cliente = Cliente(cedula, nombre, apellido, correo, telefono)
            datos.crear(cliente)
            print("Cliente guardado correctamente")
        elif opcion == 2:
            clientes = datos.consultar()
            print("---Listado de Clientes---")
            if not clientes:
                print("No hay clientes registrados.")
            for cliente in clientes:
                print(cliente)
        elif opcion == 3:
            print("Aqui se deberia modificar pero no está hecho eso")
        elif opcion == 4:
            print("Aqui se deberia eliminar pero no está hecho")
        elif opcion == 5:
            print("Saliendo del sistema")
            break
        else:
            print("Opción no válida")
                
#Invocamos al menu
if __name__ == "__main__":
    menu()
        