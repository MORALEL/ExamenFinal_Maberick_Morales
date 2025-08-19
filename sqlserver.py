
import pyodbc

def conexion():
    try:
        
        conn = pyodbc.connect(
            r"DRIVER={ODBC Driver 17 for SQL Server};"
            r"SERVER=PCDEMABERICK\SQLEXPRESS01;"
            r"DATABASE=ExamenFinal;"
            r"Trusted_Connection=yes"
        )

        cursor = conn.cursor()
        return cursor, conn
    except pyodbc.Error as e:
        print(f"Error al conectar a la base de datos: {e}")
        return None, None

def calcular_pk(consecutivo):
    return (consecutivo % 42) + 1

def obtener_mensaje_por_pk(cursor, pk):
    try:
        cursor.execute("SELECT mensaje, mision_1, mision_2, mision_3 FROM estudiante WHERE id = ?", pk)
        resultado = cursor.fetchone()
        if resultado:
            return {
                "mensaje": resultado[0],
                "mision_1": resultado[1],
                "mision_2": resultado[2],
                "mision_3": resultado[3]
            }
        else:
            raise ValueError("No se encontro el registro con ese PK.")
    except pyodbc.Error as e:
        raise ValueError(f"Error al consultar la base de datos: {e}")
