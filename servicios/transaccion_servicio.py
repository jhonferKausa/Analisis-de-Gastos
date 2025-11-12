from datetime import datetime
from dao.transaccion_dao import TransaccionDao
from modelos.transaccion import Transaccion
from utils.validaciones import validar_numero, validar_precio, validar_texto, validar_mes

class TransaccionServicio:

    def __init__(self):
        self.dao = TransaccionDao()

    def insertar_transaccion(self, data):
        campos = ["id_usuario", "id_categoria", "monto", "fecha", "descripcion"]
        if not all(k in data for k in campos):
            return {"exito": False, "mensaje": "Faltan datos"}, 400
        try:
            fecha = datetime.strptime(data["fecha"], "%Y-%m-%d").date()
        except ValueError:
            return {"exito": False, "mensaje": "Formato de fecha inválido. Usa YYYY-MM-DD"}, 400
        if not isinstance(data["monto"], (int, float)) or data["monto"] <= 0:
            return {"exito": False, "mensaje": "El monto debe ser un número positivo"}, 400
        if not data["descripcion"]:
            return {"exito": False, "mensaje": "La descripción no puede estar vacía"}, 400
        transaccion = Transaccion(None, data["id_usuario"], data["id_categoria"], data["monto"], fecha, data["descripcion"])
        resultado = self.dao.insertar(transaccion)
        codigo = 201 if resultado.get("exito") else 500
        return (resultado, codigo)

    def buscar_transaccion(self, id):
        transaccion = self.dao.buscar(id)
        if not transaccion:
            return {"exito": False, "mensaje": "No se encontro transaccion con ese ID"}, 404
        if isinstance(transaccion, dict):
            return transaccion, 500
        resultado = {"exito": True, "transaccion": transaccion.__dict__}
        codigo = 200 if resultado else 404
        return (resultado, codigo)

    def actualizar_transaccion(self, id, data):
        transaccion_actual = self.dao.buscar(id)
        if not transaccion_actual:
            return {"exito": False, "mensaje": "No se encontró la transacción"}, 404
        if "id_usuario" in data:
            transaccion_actual.id_usuario = data["id_usuario"]
        if "id_categoria" in data:
            transaccion_actual.id_categoria = data["id_categoria"]
        if "descripcion" in data:
            transaccion_actual.descripcion = data["descripcion"]
        resultado = self.dao.actualizar(transaccion_actual)
        codigo = 200 if resultado.get("exito") else 404
        return (resultado, codigo)

    def eliminar_transaccion(self, id):
        resultado = self.dao.eliminar(id)
        codigo = 200 if resultado.get("exito") else 404
        return (resultado, codigo)

    def cal_balance(self, id_usuario, anio, mes):
        if not validar_numero(anio):
            return {"exito": False, "mensaje": "el valor debe ser un numero entero"}
        if not validar_mes(mes):
            return {"exito": False, "mensaje": "el valor debe estar entre '1' y '12'"}
        resultado = self.dao.cal_balance(id_usuario, anio, mes)
        if isinstance(resultado, dict) and not resultado.get("exito", True):
            return resultado
        ingresos, gastos = resultado
        balance = ingresos - gastos
        return {
                "exito": True,
                "usuario": id_usuario,
                "mes": mes,
                "anio": anio,
                "ingresos": ingresos,
                "gastos": gastos,
                "balance": balance
                }
    
    def filtrar_trans(self, id_usuario, nombre_categoria=None, tipo_categoria=None, fecha_inicio=None, fecha_fin=None):
        resultado = self.dao.filtrar_trans(id_usuario, nombre_categoria, tipo_categoria, fecha_inicio, fecha_fin)
        if isinstance(resultado, dict) and not resultado.get("exito", True):
            return resultado
        transacciones = []
        for r in resultado:
            transacciones.append({
                "id_transaccion": r[0],
                "fecha": r[1],
                "monto": r[2],
                "categoria": r[3],
                "tipo": r[4]
            })
        return transacciones