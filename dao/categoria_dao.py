import mysql.connector
from modelos.categoria import Categoria
from database.conexion_db import obtener_conexion

class CategoriaDAO:

    def insertar(self, categoria: Categoria):
        conexion_db = None
        cursor = None
        try:
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                INSERT INTO categoria (nombre_categoria, tipo_categoria) 
                VALUES (%s, %s)
            """
            valores = (categoria.nombre_categoria, categoria.tipo_categoria)
            cursor.execute(sql, valores)
            conexion_db.commit()
            return {"exito": True, "mensaje": "Categoria registrada correctamente"}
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
                SELECT id_categoria, nombre_categoria, tipo_categoria 
                FROM categoria 
                WHERE id_categoria = %s
            """
            cursor.execute(sql, (id,))
            fila = cursor.fetchone()
            if fila:
                return Categoria(fila[0], fila[1], fila[2])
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

    def actualizar(self, categoria: Categoria):
        conexion_db = None
        cursor = None
        try:
            categoria_existente = self.buscar(categoria.id_categoria)
            if not categoria_existente:
                return {"exito": False, "mensaje": "No se encontro categoria con ese ID"}
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                UPDATE categoria 
                SET nombre_categoria = %s, tipo_categoria = %s 
                WHERE id_categoria = %s
            """
            valores = (categoria.nombre_categoria, categoria.tipo_categoria, categoria.id_categoria)
            cursor.execute(sql, valores)
            conexion_db.commit()
            return {"exito": True, "mensaje": "Categoria actualizada correctamente"}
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
            categoria_existente = self.buscar(id)
            if not categoria_existente:
                return {"exito": False, "mensaje": "No se encontro categoria con ese ID"}
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                DELETE FROM categoria
                WHERE id_categoria = %s
            """
            cursor.execute(sql, (id,))
            conexion_db.commit()
            return {"exito": True, "mensaje": "Categoria eliminada correctamente"}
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