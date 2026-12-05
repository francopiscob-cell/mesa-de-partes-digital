"""
pruebas.py - Casos de prueba automáticos (normales y límite).
Trabaja sobre un archivo temporal para no tocar el archivo real del sistema.
Para cambiar los datos de prueba, edita la sección "Datos de prueba".
"""
import os
from datetime import datetime

import archivo
from algoritmos import buscar_por_codigo, buscar_por_dni, contar_por_nivel, ordenar_por_prioridad
from config import C_EST, C_PRIO
from validaciones import (es_codigo_valido, es_dni_valido, es_nombre_valido,
                          es_telefono_valido, generar_codigo, normalizar_nombre)

# Datos de prueba: (nombre, dni, celular, lugar, opción de trámite, detalle)
DATOS_PRUEBA = [
    ("Rosa Quispe", "45879632", "987654321", "Santa Anita", "4", "Falta de insumos"),
    ("Juan Pérez", "70123456", "912345678", "Ate", "3", "Paracetamol x20"),
    ("Ana Torres", "40111222", "998877665", "Santa Anita", "2", "Caída en casa"),
    ("Rosa Quispe", "45879632", "987654321", "Santa Anita", "1", "Fiebre alta"),
]


def ejecutar_pruebas():
    archivo_real = archivo.ARCHIVO
    archivo.ARCHIVO = "prueba_mesa_de_partes.xlsx"
    if os.path.exists(archivo.ARCHIVO):
        os.remove(archivo.ARCHIVO)

    resultados = []

    def caso(descripcion, esperado, obtenido):
        resultados.append((descripcion, esperado, obtenido, esperado == obtenido))

    try:
        # --- Validación de datos
        caso("DNI válido '45879632'", True, es_dni_valido("45879632"))
        caso("DNI de 7 dígitos '4587963'", False, es_dni_valido("4587963"))
        caso("DNI con letra '4587A632'", False, es_dni_valido("4587A632"))
        caso("DNI vacío ''", False, es_dni_valido(""))
        caso("Celular válido '987654321'", True, es_telefono_valido("987654321"))
        caso("Celular que empieza en 8", False, es_telefono_valido("887654321"))
        caso("Nombre 'Rosa Quispe Huamán'", True, es_nombre_valido("Rosa Quispe Huamán"))
        caso("Nombre sin apellido 'Rosa'", False, es_nombre_valido("Rosa"))
        caso("Nombre con número 'R0sa Quispe'", False, es_nombre_valido("R0sa Quispe"))
        caso("Normalizar '  rosa  QUISPE '", "Rosa Quispe", normalizar_nombre("  rosa  QUISPE "))

        # --- Cadenas: código del expediente
        caso("Generar código N° 7 año 2026", "MP-2026-0007", generar_codigo(7, 2026))
        caso("Código 'mp-2026-0007' en minúsculas", True, es_codigo_valido("mp-2026-0007".upper()))
        caso("Código mal formado 'MP-26-7'", False, es_codigo_valido("MP-26-7"))

        # --- Persistencia: guardar y volver a leer del archivo
        for datos in DATOS_PRUEBA:
            archivo.guardar_solicitud(*datos)
        registros = archivo.leer_registros()
        caso("Persistencia: registros leídos del archivo", len(DATOS_PRUEBA), len(registros))
        caso("Estado inicial de un registro", "Pendiente", registros[0][C_EST])

        # --- Ordenamiento por prioridad
        ordenados = ordenar_por_prioridad(registros)
        caso("Primero va una solicitud CRÍTICA", 1, ordenados[0][C_PRIO])
        caso("Último va el soporte (NORMAL)", 3, ordenados[-1][C_PRIO])
        caso("Ordenar lista vacía", [], ordenar_por_prioridad([]))

        # --- Búsquedas
        anio = datetime.now().year
        caso("Buscar código existente (3er registro)", 2,
             buscar_por_codigo(registros, generar_codigo(3, anio))[0])
        caso("Buscar código inexistente", -1,
             buscar_por_codigo(registros, generar_codigo(99, anio))[0])
        caso("Buscar en lista vacía", -1, buscar_por_codigo([], "MP-2026-0001")[0])
        caso("Buscar DNI con 2 solicitudes", 2, len(buscar_por_dni(registros, "45879632")))
        caso("Buscar DNI sin solicitudes", 0, len(buscar_por_dni(registros, "11111111")))

        # --- Actualización de estado
        caso("Cambiar estado de expediente existente", True,
             archivo.cambiar_estado(generar_codigo(2, anio), "Atendido"))
        registros = archivo.leer_registros()
        caso("El nuevo estado quedó guardado", "Atendido", registros[1][C_EST])
        caso("Cambiar estado de código inexistente", False,
             archivo.cambiar_estado(generar_codigo(99, anio), "Atendido"))

        # --- Conteo
        caso("Conteo por nivel [CRÍTICA, MEDIA, NORMAL]", [2, 1, 1], contar_por_nivel(registros))
    finally:
        if os.path.exists(archivo.ARCHIVO):
            os.remove(archivo.ARCHIVO)
        archivo.ARCHIVO = archivo_real

    # --- Reporte
    print("\n=== RESULTADOS DE LAS PRUEBAS ===")
    print(f"{'N°':<4}{'CASO':<45}{'ESPERADO':<18}{'OBTENIDO':<18}RESULTADO")
    print("-" * 95)
    aprobados = 0
    for i, (descripcion, esperado, obtenido, ok) in enumerate(resultados, start=1):
        aprobados += ok
        print(f"{i:<4}{descripcion[:43]:<45}{str(esperado)[:16]:<18}"
              f"{str(obtenido)[:16]:<18}{'PASÓ' if ok else 'FALLÓ'}")
    print("-" * 95)
    print(f"Aprobados: {aprobados} de {len(resultados)}")
    return aprobados, len(resultados)


if __name__ == "__main__":
    ejecutar_pruebas()
