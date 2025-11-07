import mysql.connector
from modelos.usuario import Usuario
from database.conexion_db import obtener_conexion

class UsuarioDAO:

    def insertar(self, usuario: Usuario):
        conexion_db = None
        cursor = None
        try:
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                INSERT INTO usuario (nombre_usuario, email, contrasena)
                VALUES (%s, %s, %s)
            """
            valores = (usuario.nombre_usuario, usuario.email, usuario.contrasena)
            cursor.execute(sql, valores)
            conexion_db.commit()
            return {"exito": True, "mensaje": "Usuario registrado correctamente"}
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "Error inesperado",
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
                SELECT id_usuario, nombre_usuario, email, contrasena
                FROM usuario
                WHERE id_usuario = %s
            """
            cursor.execute(sql, (id,))
            fila = cursor.fetchone()
            if fila:
                return Usuario(fila[0], fila[1], fila[2], fila[3])
            else:
                return None
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "Error inesperado",
                    "error": str(e)}
        finally:
            if cursor:
                cursor.close()
            if conexion_db:
                conexion_db.close()

    def actualizar(self, usuario: Usuario):
        conexion_db = None
        cursor = None
        try:
            usuario_existente = self.buscar(usuario.id_usuario)
            if not usuario_existente:
                return {"exito": False, "mensaje": "No se encontro usuario con ese ID"}
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                UPDATE usuario
                SET nombre_usuario = %s, email = %s, contrasena = %s
                WHERE id_usuario = %s
            """
            valores = (usuario.nombre_usuario, usuario.email, usuario.contrasena, usuario.id_usuario)
            cursor.execute(sql, valores)
            conexion_db.commit()
            return {"exito": True, "mensaje": "Usuario actualizado correctamente"}
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "Error inesperado",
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
            usuario_existente = self.buscar(id)
            if not usuario_existente:
                return {"exito": False, "mensaje": "No se encontro usuario con ese ID"}
            conexion_db = obtener_conexion()
            cursor = conexion_db.cursor()
            sql = """
                DELETE FROM usuario
                WHERE id_usuario = %s
            """
            cursor.execute(sql, (id,))
            conexion_db.commit()
            return {"exito": True, "mensaje": "Usuario eliminado correctamente"}
        except mysql.connector.Error as err:
            return {"exito": False,
                    "mensaje": "Error en la base de datos",
                    "error": str(err)}
        except Exception as e:
            return {"exito": False,
                    "mensaje": "Error inesperado",
                    "error": str(e)}
        finally:
            if cursor:
                cursor.close()
            if conexion_db:
                conexion_db.close()