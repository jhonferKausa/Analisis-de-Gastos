class Transaccion:
    def __init__(self, id_transaccion, id_usuario, id_categoria, monto, fecha, descripcion):
        self.id_transaccion = id_transaccion
        self.id_usuario = id_usuario
        self.id_categoria = id_categoria
        self.monto = monto
        self.fecha = fecha
        self.descripcion = descripcion

    def __str__(self):
        return f"Transaccion(ID_Trans: {self.id_transaccion}, ID_User: {self.id_usuario}, ID_Cat: {self.id_categoria}, Monto: {self.monto}, Fecha: {self.fecha}, Descrip: {self.descripcion})"