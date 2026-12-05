"""
algoritmos.py - Ordenamiento, búsquedas y conteo sobre la lista de registros.
Cada registro es una fila (tupla) del archivo; la lista completa funciona
como un arreglo bidimensional: registros[fila][columna].
"""
from config import C_COD, C_DNI, C_FECHA, C_PRIO


def ordenar_por_prioridad(registros):
    """Ordenamiento por inserción.
    Criterio: prioridad (1 = más grave) y, con la misma prioridad, la más antigua
    primero. La fecha 'AAAA-MM-DD HH:MM:SS' se puede comparar como texto."""
    lista = list(registros)
    for i in range(1, len(lista)):
        actual = lista[i]
        clave = (actual[C_PRIO], actual[C_FECHA])
        j = i - 1
        while j >= 0 and (lista[j][C_PRIO], lista[j][C_FECHA]) > clave:
            lista[j + 1] = lista[j]   # desplaza el elemento a la derecha
            j -= 1
        lista[j + 1] = actual
    return lista


def buscar_por_codigo(registros, codigo):
    """Búsqueda binaria. Funciona porque los registros se guardan en el orden
    en que se crean y los códigos crecen (MP-2026-0001 < MP-2026-0002 ...).
    Devuelve (posición, pasos); posición = -1 si no existe."""
    izquierda, derecha = 0, len(registros) - 1
    pasos = 0
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        pasos += 1
        codigo_medio = registros[medio][C_COD]
        if codigo_medio == codigo:
            return medio, pasos
        if codigo_medio < codigo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1, pasos


def buscar_por_dni(registros, dni):
    """Búsqueda secuencial: recorre todos los registros, porque un mismo DNI
    puede tener varias solicitudes."""
    encontrados = []
    for registro in registros:
        if registro[C_DNI] == dni:
            encontrados.append(registro)
    return encontrados


def contar_por_nivel(registros):
    """Arreglo de contadores: cuántas solicitudes hay de cada prioridad."""
    conteo = [0, 0, 0]                      # índices 0, 1, 2 -> prioridad 1, 2, 3
    for registro in registros:
        conteo[registro[C_PRIO] - 1] += 1
    return conteo
