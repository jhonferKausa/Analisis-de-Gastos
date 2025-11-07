from dao.categoria_dao import CategoriaDAO
from modelos.categoria import Categoria

class CategoriaServicio:

    def __init__(self):
        self.dao = CategoriaDAO()

    def insertar_categoria(self, data):
        nombre = data["nombre_categoria"]
        tipo = str(data["tipo_categoria"]).lower()
        if not nombre or not tipo:
            return {"exito": False, "mensaje": "faltan datos"}, 400
        if tipo not in ["ingreso", "gasto"]:
            return {"exito": False, "mensaje": "el tipo de categoria debe ser 'ingreso' o 'gasto'"}, 400
        categoria = Categoria(None, nombre, tipo)
        resultado = self.dao.insertar(categoria)
        codigo = 201 if resultado.get("exito") else 500
        return (resultado, codigo)
    
    def buscar_categoria(self, id):
        categoria = self.dao.buscar(id)
        if not categoria:
            return {"exito": False, "mensaje": "No se encontro categoria con ese ID"}, 404
        if isinstance(categoria, dict):
            return categoria, 500
        resultado = {"exito": True, "categoria": categoria.__dict__}
        codigo = 200 if categoria else 404
        return (resultado, codigo)
    
    def actualizar_categoria(self, id, data):
        nombre = data.get("nombre_categoria")
        tipo = str(data.get("tipo_categoria")).lower()
        if not nombre or not tipo:
            return {"exito": False, "mensaje": "faltan datos"}, 400
        if tipo not in ["ingreso", "gasto"]:
            return {"exito": False, "mensaje": "el tipo de categoria debe ser 'ingreso' o 'gasto'"}, 400
        categoria = Categoria(id, nombre, tipo)
        resultado = self.dao.actualizar(categoria)
        codigo = 200 if resultado.get("exito") else 404
        return (resultado, codigo)
    
    def eliminar_categoria(self, id):
        resultado = self.dao.eliminar(id)
        codigo = 200 if resultado.get("exito") else 404
        return (resultado, codigo)