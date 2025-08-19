
from utils import (
    normalizar_espacios,
    capitalizar_titulo,
    verificar_punto_final,
    eliminar_caracteres_especiales,
    reemplazar_guiones_por_espacios
)

class Mision:
    def __init__(self, mensaje, misiones):
        self.__mensaje = mensaje
        self.__misiones = misiones
        self.__funciones_usadas = []

    def resolver(self):
        for mision in self.__misiones:
            if "espacios dobles" in mision:
                self.__mensaje = normalizar_espacios(self.__mensaje)
                self.__funciones_usadas.append("normalizar_espacios")
            elif "capitalización" in mision:
                self.__mensaje = capitalizar_titulo(self.__mensaje)
                self.__funciones_usadas.append("capitalizar_titulo")
            elif "punto final" in mision:
                self.__mensaje = verificar_punto_final(self.__mensaje)
                self.__funciones_usadas.append("verificar_punto_final")
            elif "caracteres especiales" in mision:
                self.__mensaje = eliminar_caracteres_especiales(self.__mensaje)
                self.__funciones_usadas.append("eliminar_caracteres_especiales")
            elif "guiones por espacios" in mision:
                self.__mensaje = reemplazar_guiones_por_espacios(self.__mensaje)
                self.__funciones_usadas.append("reemplazar_guiones_por_espacios")
        return self.__mensaje, self.__funciones_usadas
