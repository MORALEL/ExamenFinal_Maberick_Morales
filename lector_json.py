
import re
import difflib
import json


class LectorJSON:
    def __init__(self, ruta_archivo):
        self.__ruta_archivo = ruta_archivo
        self.__datos = []

    def cargar_datos(self):
        with open(self.__ruta_archivo, 'r', encoding='utf-8') as archivo:
            contenido = json.load(archivo)
            estudiantes = contenido.get("estudiantes", [])
            print(f"Se encontraron {len(estudiantes)} bloques de estudiantes.")
            for estudiante in estudiantes:
                self.__datos.append({
                    "nombre": estudiante.get("nombre", "").strip(),
                    "apellido": estudiante.get("apellido", "").strip(),
                    "bd": estudiante.get("bd", "").strip(),
                    "consecutivo": int(estudiante.get("consecutivo", 0))
                })

    def mostrar_estudiantes(self):
        for estudiante in self.__datos:
            print(estudiante)

    @staticmethod
    def limpiar_texto(texto):
        return re.sub(r'[^a-z0-9]', '', texto.lower())

    def filtrar_por_nombre(self, nombre_busqueda):
        nombre_busqueda = self.limpiar_texto(nombre_busqueda)

        for estudiante in self.__datos:
            nombre_actual = self.limpiar_texto(estudiante.get('nombre', ''))
            if nombre_busqueda == nombre_actual:
                return estudiante

        nombres_normalizados = [
            self.limpiar_texto(estudiante.get('nombre', '')) for estudiante in self.__datos
        ]
        coincidencias = difflib.get_close_matches(nombre_busqueda, nombres_normalizados, n=1, cutoff=0.4)
        if coincidencias:
            nombre_encontrado = coincidencias[0]
            for estudiante in self.__datos:
                if self.limpiar_texto(estudiante.get('nombre', '')) == nombre_encontrado:
                    return estudiante

        raise ValueError(f"No se encontro el estudiante con nombre similar a '{nombre_busqueda}'.")
