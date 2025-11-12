import mysql.connector
from modelos.transaccion import Transaccion
from database.conexion_db import obtener_conexion

class TransaccionDao:

    def insertar(self, transaccion: Transaccion):
        conexion_db = None
        cursor = None
        try:
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                INSERT INTO transaccion (id_usuario, id_categoria, monto, fecha, descripcion)
                VALUES (%s, %s, %s, %s, %s)
            """
            valores = (transaccion.id_usuario, transaccion.id_categoria, transaccion.monto, transaccion.fecha, transaccion.descripcion)
            cursor.execute(sql, valores)
            conexion_db.commit()
            return {"exito": True, "mensaje": "Transaccion registrada correctamente"}
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "error inesperado",
                    "error": str(e)}
        finally:
            if cursor:
                cursor.close()
            if conexion_db:
                conexion_db.close()

    def buscar(self, id):
        conexion_db = None
        cursor = None
        try:
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                SELECT id_transaccion, id_usuario, id_categoria, monto, fecha, descripcion
                FROM transaccion
                WHERE id_transaccion = %s
            """
            cursor.execute(sql, (id,))
            fila = cursor.fetchone()
            if fila:
                return Transaccion(fila[0], fila[1], fila[2], fila[3], fila[4], fila[5])
            else:
                return None
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "error inesperado",
                    "error": str(e)}
        finally:
            if cursor:
                cursor.close()
            if conexion_db:
                conexion_db.close()

    def actualizar(self, transaccion: Transaccion):
        conexion_db = None
        cursor = None
        try:
            transaccion_existente = self.buscar(transaccion.id_transaccion)
            if not transaccion_existente:
                return {"exito": False, "mensaje": "No se encontro transaccion con ese ID"}
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                UPDATE transaccion
                SET id_usuario = %s, id_categoria = %s, descripcion = %s
                WHERE id_transaccion = %s
            """
            valores = (transaccion.id_usuario, transaccion.id_categoria, transaccion.descripcion, transaccion.id_transaccion)
            cursor.execute(sql, valores)
            conexion_db.commit()
            return {"exito": True, "mensaje": "Transaccion actualizada correctamente"}
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "error inesperado",
                    "error": str(e)}
        finally:
            if cursor:
                cursor.close()
            if conexion_db:
                conexion_db.close()

    def eliminar(self, id):
        conexion_db = None
        cursor = None
        try:
            transaccion_existente = self.buscar(id)
            if not transaccion_existente:
                return {"exito": False, "mensaje": "No se encontro transaccion con ID"}
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                DELETE FROM transaccion
                WHERE id_transaccion = %s
            """
            cursor.execute(sql, (id,))
            conexion_db.commit()
            return {"exito": True, "mensaje": "Transaccion eliminada correctamente"}
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "error inesperado",
                    "error": str(e)}
        finally:
            if cursor:
                cursor.close()
            if conexion_db:
                conexion_db.close()

    def cal_balance(self, id_usuario, anio, mes):
        conexion_db = None
        cursor = None
        try:
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                SELECT c.tipo_categoria, SUM(t.monto) AS total
                FROM transaccion t
                JOIN categoria c ON t.id_categoria = c.id_categoria
                WHERE t.id_usuario = %s
                    AND YEAR(t.fecha) = %s
                    AND MONTH(t.fecha) = %s
                GROUP BY c.tipo_categoria
            """
            cursor.execute(sql, (id_usuario, anio, mes,))
            resultados = cursor.fetchall()
            ingresos = 0
            gastos = 0
            for tipo_categoria, total in resultados:
                if tipo_categoria.lower() == "ingreso":
                    ingresos = total
                elif tipo_categoria.lower() == "gasto":
                    gastos = total
            return (ingresos, gastos)
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "error inesperado",
                    "error": str(e)}
        finally:
            if cursor:
                cursor.close()
            if conexion_db:
                conexion_db.close()

    def filtrar_trans(self, id_usuario, nombre_categoria=None, tipo_categoria=None, fecha_inicio=None, fecha_fin=None):
        conexion_db = None
        cursor = None
        try:
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                SELECT t.id_transaccion, t.fecha, t.monto, c.nombre_categoria, c.tipo_categoria
                FROM transaccion t
                JOIN categoria c ON t.id_categoria = c.id_categoria
                WHERE t.id_usuario = %s
            """
            valores = [id_usuario]
            if nombre_categoria:
                sql += " AND c.nombre_categoria = %s"
                valores.append(nombre_categoria)
            if tipo_categoria:
                sql += " AND c.tipo_categoria = %s"
                valores.append(tipo_categoria)
            if fecha_inicio and fecha_fin:
                sql += " AND t.fecha BETWEEN %s AND %s"
                valores.extend([fecha_inicio, fecha_fin])
            cursor.execute(sql, valores)
            resultados = cursor.fetchall()
            return resultados
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "error inesperado",
                    "error": str(e)}
        finally:
            if cursor:
                cursor.close()
            if conexion_db:
                conexion_db.close()