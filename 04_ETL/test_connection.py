import pyodbc

from config import CONNECTION_STRING


try:

    conn = pyodbc.connect(CONNECTION_STRING)

    print(" Conexión exitosa a SQL Server")

    conn.close()


except Exception as error:

    print(" Error de conexión:")
    print(error)