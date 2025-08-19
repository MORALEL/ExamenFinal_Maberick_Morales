
import re

def normalizar_espacios(texto):
    return re.sub(r'\s+', ' ', texto.strip())

def capitalizar_titulo(texto):
    return texto.title()

def verificar_punto_final(texto):
    return texto if texto.endswith('.') else texto + '.'

def eliminar_caracteres_especiales(texto):
    return re.sub(r'^[^a-zA-Z0-9]+|[^a-zA-Z0-9]+$', '', texto)

def reemplazar_guiones_por_espacios(texto):
    return texto.replace('-', ' ')
