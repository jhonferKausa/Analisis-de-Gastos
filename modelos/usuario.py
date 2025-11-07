class Usuario:

    def __init__(self, id_usuario, nombre_usuario, email, contrasena):
        self.id_usuario = id_usuario
        self.nombre_usuario = nombre_usuario
        self.email = email
        self.contrasena = contrasena

    def __str__(self):
        return f"Usuario(ID_User: {self.id_usuario}, Nombre_User: {self.nombre_usuario}, email_User: {self.email}, Password: {self.contrasena})"