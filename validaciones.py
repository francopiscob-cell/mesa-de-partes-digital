"""
validaciones.py - Reglas para aceptar o rechazar los datos ingresados.
Cada función recibe un texto y devuelve True/False (o un texto limpio),
por eso se pueden probar sin necesidad de teclado.
"""
from config import PREFIJO_CODIGO


def es_dni_valido(dni):
    """DNI peruano: exactamente 8 dígitos."""
    return dni.isdigit() and len(dni) == 8


def es_telefono_valido(telefono):
    """Celular peruano: 9 dígitos y empieza en 9."""
    return telefono.isdigit() and len(telefono) == 9 and telefono[0] == "9"


def es_nombre_valido(nombre):
    """Al menos nombre y apellido, solo letras (acepta tildes y ñ)."""
    partes = nombre.split()
    return len(partes) >= 2 and all(p.isalpha() for p in partes)


def normalizar_nombre(nombre):
    """'  rosa   QUISPE ' -> 'Rosa Quispe'"""
    return " ".join(p.capitalize() for p in nombre.split())


def generar_codigo(numero, anio):
    """Código único del expediente: MP-2026-0007"""
    return f"{PREFIJO_CODIGO}-{anio}-{numero:04d}"


def es_codigo_valido(codigo):
    """Comprueba el formato MP-AAAA-NNNN separando la cadena por guiones."""
    partes = codigo.split("-")
    return (len(partes) == 3 and partes[0] == PREFIJO_CODIGO
            and partes[1].isdigit() and len(partes[1]) == 4
            and partes[2].isdigit() and len(partes[2]) == 4)
