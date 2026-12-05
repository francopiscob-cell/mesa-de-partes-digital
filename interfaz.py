"""
interfaz.py - Pantallas del sistema: lo que el usuario ve y escribe.
Aquí van los input() y print(); la lógica está en los otros módulos.
"""
import archivo
from algoritmos import buscar_por_codigo, buscar_por_dni, contar_por_nivel, ordenar_por_prioridad
from config import (C_COD, C_DNI, C_EST, C_FECHA, C_NIVEL, C_NOMBRE, C_TIPO,
                    ESTADOS, HOJA_PRIORIDAD, SOLICITUDES, TELEFONOS_EMERGENCIA)
from validaciones import (es_codigo_valido, es_dni_valido, es_nombre_valido,
                          es_telefono_valido, normalizar_nombre)


# ------------------------------------------------------------ entrada de datos
def pedir_validado(mensaje, validador, error):
    """Repite la pregunta hasta que el validador acepte el dato."""
    while True:
        valor = input(mensaje).strip()
        if validador(valor):
            return valor
        print(f"  {error}")


def pedir_dni():
    return pedir_validado("DNI (8 dígitos): ", es_dni_valido,
                          "DNI inválido. Debe tener exactamente 8 números.")


def pedir_tipo():
    print("\n¿Qué tipo de atención desea?")
    for clave, (nombre, _, _) in SOLICITUDES.items():
        print(f"  {clave}. {nombre}")
    return pedir_validado("Elija una opción (1-4): ", lambda op: op in SOLICITUDES,
                          "Opción inválida. Escriba 1, 2, 3 o 4.")


def pedir_codigo():
    codigo = input("Código del expediente (ej. MP-2026-0001): ").strip().upper()
    if not es_codigo_valido(codigo):
        print("  Formato de código inválido. Debe ser MP-AAAA-NNNN.")
        return None
    return codigo


# ------------------------------------------------------------ salida de datos
def imprimir_ticket(registro):
    linea = "  +" + "-" * 61 + "+"
    print("\n" + linea)
    print(f"  |{'COMPROBANTE DE REGISTRO - MESA DE PARTES DIGITAL':^61}|")
    print(linea)
    campos = [("Código", C_COD), ("Fecha", C_FECHA), ("Nombre", C_NOMBRE),
              ("DNI", C_DNI), ("Tipo", C_TIPO), ("Estado", C_EST)]
    for etiqueta, columna in campos:
        print(f"  | {etiqueta:<7}: {str(registro[columna])[:50]:<50} |")
    print(linea)


def imprimir_tabla(registros):
    print(f"{'CÓDIGO':<14}{'NIVEL':<9}{'FECHA':<20}{'NOMBRE':<24}{'DNI':<10}{'TIPO':<50}{'ESTADO'}")
    print("-" * 140)
    for f in registros:
        print(f"{f[C_COD]:<14}{f[C_NIVEL]:<9}{f[C_FECHA]:<20}{f[C_NOMBRE][:22]:<24}"
              f"{f[C_DNI]:<10}{f[C_TIPO]:<50}{f[C_EST]}")


def hay_registros():
    if not archivo.existe_archivo() or not archivo.leer_registros():
        print("\nAún no hay solicitudes registradas.")
        return False
    return True


# ------------------------------------------------------------ pantallas
def registrar():
    print("\n=== NUEVA SOLICITUD ===")
    nombre = normalizar_nombre(pedir_validado(
        "Nombre completo: ", es_nombre_valido, "Ingrese nombre y apellido, solo letras."))
    dni = pedir_dni()
    telefono = pedir_validado("Celular (9 dígitos): ", es_telefono_valido,
                              "Celular inválido. Debe tener 9 números y empezar en 9.")
    lugar = pedir_validado("Lugar (distrito / dirección / establecimiento): ",
                           lambda t: len(t) >= 3, "Ingrese al menos 3 caracteres.")
    opcion = pedir_tipo()
    detalle = input("Detalle breve (opcional): ").strip()

    codigo, nivel = archivo.guardar_solicitud(nombre, dni, telefono, lugar, opcion, detalle)
    if nivel == "CRÍTICA":
        print(TELEFONOS_EMERGENCIA)

    registros = archivo.leer_registros()
    posicion, _ = buscar_por_codigo(registros, codigo)
    imprimir_ticket(registros[posicion])
    print(f"  Guarde su código {codigo} para consultar su trámite.")


def ver_priorizadas():
    if not hay_registros():
        return
    wb = archivo.abrir_libro()
    registros = ordenar_por_prioridad(archivo.leer_registros(wb))
    archivo.actualizar_hoja_priorizada(wb)
    wb.save(archivo.ARCHIVO)

    print("\n=== SOLICITUDES PRIORIZADAS (más graves primero) ===")
    imprimir_tabla(registros)
    conteo = contar_por_nivel(registros)
    print(f"\nTotal: {len(registros)}  |  CRÍTICA: {conteo[0]}  MEDIA: {conteo[1]}  "
          f"NORMAL: {conteo[2]}")


def buscar():
    if not hay_registros():
        return
    registros = archivo.leer_registros()
    print("\n  1. Buscar por código de expediente")
    print("  2. Buscar por DNI")
    op = input("Opción: ").strip()
    if op == "1":
        codigo = pedir_codigo()
        if codigo is None:
            return
        posicion, pasos = buscar_por_codigo(registros, codigo)
        if posicion == -1:
            print(f"  No existe el expediente {codigo}. (comparaciones: {pasos})")
        else:
            imprimir_ticket(registros[posicion])
            print(f"  Encontrado en {pasos} comparación(es) entre {len(registros)} registros.")
    elif op == "2":
        dni = pedir_dni()
        encontrados = buscar_por_dni(registros, dni)
        if not encontrados:
            print(f"  No hay solicitudes para el DNI {dni}.")
        else:
            print(f"\n  {len(encontrados)} solicitud(es) del DNI {dni}:\n")
            imprimir_tabla(encontrados)
    else:
        print("  Opción inválida.")


def actualizar_estado():
    if not hay_registros():
        return
    codigo = pedir_codigo()
    if codigo is None:
        return
    registros = archivo.leer_registros()
    posicion, _ = buscar_por_codigo(registros, codigo)
    if posicion == -1:
        print(f"  No existe el expediente {codigo}.")
        return
    print(f"  Estado actual: {registros[posicion][C_EST]}")
    for i, estado in enumerate(ESTADOS, start=1):
        print(f"  {i}. {estado}")
    op = pedir_validado("Nuevo estado (1-3): ", lambda t: t in ("1", "2", "3"),
                        "Escriba 1, 2 o 3.")
    nuevo = ESTADOS[int(op) - 1]
    archivo.cambiar_estado(codigo, nuevo)
    print(f"  Expediente {codigo} actualizado a '{nuevo}'.")
