class Cliente:
    # Metodo constructor (se ejecuta al crear el objeto)
    def __init__(self, cedula, nombre, apellido, correo, telefono):
        # Atributos de instancia (unicos para cada objeto)
       self.cedula = cedula
       self.nombre = nombre
       self.apellido = apellido
       self.correo = correo
       self.telefono = telefono
    #Metodo str: Sirve presentar la información que tiene el objeto cliente
    def __str__(self):
        return self.cedula + " " + self.nombre + " " + self.apellido + " " + self.correo + " " + self.telefono