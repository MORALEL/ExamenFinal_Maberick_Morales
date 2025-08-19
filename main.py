
from lector_json import LectorJSON
from sqlserver import conexion, calcular_pk, obtener_mensaje_por_pk
from mision import Mision

def main():
    nombre_estudiante = "M@B3R1CK R@NS3L"
    lector = LectorJSON("data/archivo1.json")
    lector.cargar_datos()

    print("="*60)
    print("ESTUDIANTES CARGADOS Y NOMBRES NORMALIZADOS")
    print("="*60)
    for i, estudiante in enumerate(lector._LectorJSON__datos, 1):
        nombre_original = estudiante["nombre"]
        nombre_normalizado = LectorJSON.limpiar_texto(nombre_original)
        print(f"{i:02d}. {nombre_original:<30} → {nombre_normalizado}")

    print("\n" + "="*60)
    print("BUSCANDO MI NOMBRE NORMALIZADO")
    print("="*60)
    nombre_normalizado = LectorJSON.limpiar_texto(nombre_estudiante)
    print(f"Nombre buscado: {nombre_estudiante} → {nombre_normalizado}")

    try:
        estudiante = lector.filtrar_por_nombre(nombre_estudiante)
        consecutivo = estudiante["consecutivo"]
        pk = calcular_pk(consecutivo)

        cursor, conn = conexion()
        if not cursor:
            print("No se pudo conectar a la base de datos.")
            return

        registro = obtener_mensaje_por_pk(cursor, pk)
        mensaje = registro["mensaje"]
        misiones = [registro["mision_1"], registro["mision_2"], registro["mision_3"]]

        mision = Mision(mensaje, misiones)
        mensaje_corregido, funciones_usadas = mision.resolver()

        print("\n" + "="*60)
        print("MENSAJE CORREGIDO")
        print("="*60)
        print(f"\n{mensaje_corregido}\n")


        print("FUNCIONES UTILIZADAS:")
        for funcion in funciones_usadas:
            print(f" - {funcion}")

    except ValueError as e:
        print(f"Error: {e}")

    finally:
        if 'conn' in locals():
            conn.close()

    print("\n" + "="*60)
    print("LISTA DE ESTUDIANTES")
    print("="*60)
    for est in lector._LectorJSON__datos:
        print(f"{est['nombre']} {est['apellido']} (BD: {est['bd']}, Consecutivo: {est['consecutivo']})")

if __name__ == "__main__":
    main()
