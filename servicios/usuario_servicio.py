from dao.usuario_dao import UsuarioDAO
from modelos.usuario import Usuario

class UsuarioServicio:

    def __init__(self):
        self.dao = UsuarioDAO()

    def insertar_usuario(self, data):
        nombre = data.get("nombre_usuario")
        email = data.get("email")
        contrasena = data.get("contrasena")
        if not nombre or not email or not contrasena:
            return {"exito": False, "mensaje": "faltan datos"}, 400
        usuario = Usuario(None, nombre, email, contrasena)
        resultado = self.dao.insertar(usuario)
        codigo = 201 if resultado.get("exito") else 500
        return (resultado, codigo)
    
    def buscar_usuario(self, id):
        usuario = self.dao.buscar(id)
        if not usuario:
            return {"exito": False, "mensaje": "No se encontro usuario con ese ID"}, 404
        if isinstance(usuario, dict):
            return usuario, 500
        resultado = {"exito": True, "usuario": usuario.__dict__}
        codigo = 200 if usuario else 404
        return (resultado, codigo)
    
    def actualizar_usuario(self, id, data):
        nombre = data.get("nombre_usuario")
        email = data.get("email")
        contrasena = data.get("contrasena")
        if not nombre or not email or not contrasena:
            return {"exito": False,"mensaje": "faltan datos"}, 400
        usuario = Usuario(id, nombre, email, contrasena)
        resultado = self.dao.actualizar(usuario)
        codigo = 200 if resultado.get("exito") else 404
        return (resultado, codigo)
    
    def eliminar_usuario(self, id):
        resultado = self.dao.eliminar(id)
        codigo = 200 if resultado.get("exito") else 404
        return (resultado, codigo)