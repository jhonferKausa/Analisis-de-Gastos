class Categoria:
    def __init__(self, id_categoria, nombre_categoria, tipo_categoria):
        self.id_categoria = id_categoria
        self.nombre_categoria = nombre_categoria
        self.tipo_categoria = tipo_categoria

    def __str__(self):
        return f"Categoria(ID_Cat: {self.id_categoria}, Nombre_Cat: {self.nombre_categoria}, Tipo_Cat: {self.tipo_categoria})"