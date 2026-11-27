class Factura:
    # Metodo constructor (se ejecuta al crear el objeto)
        def __init__(self, fecha, cliente, subtotal, iva, total):
            # Atributos de instancia (unicos para cada objeto)
           self.fecha = fecha
           self.cliente = cliente
           self.subtotal = subtotal
           self.iva = iva
           self.total = total