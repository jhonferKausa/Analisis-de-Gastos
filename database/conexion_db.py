import mysql.connector


def obtener_conexion():
    try:
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="analisis_gastos"
        )

        if mydb.is_connected():
            print("Conexion exitosa a la base de datos")
            return mydb
    except mysql.connector.Error as err:
        print(f"Error al conectar a la base de datos: {err}")
        return None