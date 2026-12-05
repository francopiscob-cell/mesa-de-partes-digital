"""
archivo.py - Persistencia de datos en un archivo Excel (.xlsx).
Se eligió Excel porque el personal ya usa hojas de cálculo y puede abrir
el archivo sin instalar nada adicional.
"""
import os
import shutil
from datetime import datetime

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from config import (C_EST, C_NUM, C_PRIO, COLORES, ENCABEZADOS, ESTADOS,
                    HOJA_PRIORIDAD, HOJA_REGISTRO, SOLICITUDES)
from algoritmos import buscar_por_codigo, ordenar_por_prioridad
from validaciones import generar_codigo

ARCHIVO = "mesa_de_partes.xlsx"   # en Colab se cambia por una ruta en Google Drive


def configurar_ruta_archivo():
    """En Google Colab guarda el Excel en Google Drive, porque el disco de
    Colab se borra al cerrar la sesión. Fuera de Colab usa la carpeta actual."""
    global ARCHIVO
    try:
        from google.colab import drive  # este módulo solo existe dentro de Colab
    except ImportError:
        return
    drive.mount("/content/drive")
    carpeta = "/content/drive/MyDrive/MesaDePartes"
    os.makedirs(carpeta, exist_ok=True)
    ARCHIVO = os.path.join(carpeta, "mesa_de_partes.xlsx")


def existe_archivo():
    return os.path.exists(ARCHIVO)


def dar_formato_encabezado(ws):
    for celda in ws[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor="1F4E78")
        celda.alignment = Alignment(horizontal="center", vertical="center")
    ws.freeze_panes = "A2"


def ajustar_columnas(ws):
    for col in ws.columns:
        ancho = max(len(str(c.value)) if c.value else 0 for c in col)
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(ancho + 3, 50)


def crear_libro():
    wb = Workbook()
    ws = wb.active
    ws.title = HOJA_REGISTRO
    ws.append(ENCABEZADOS)
    dar_formato_encabezado(ws)
    return wb


def abrir_libro():
    """Abre el Excel; si no existe lo crea. Si es de una versión anterior
    (otras columnas), lo respalda y empieza uno nuevo."""
    if not existe_archivo():
        return crear_libro()
    wb = load_workbook(ARCHIVO)
    if HOJA_REGISTRO in wb.sheetnames:
        encabezados_actuales = [c.value for c in wb[HOJA_REGISTRO][1]]
        if encabezados_actuales == ENCABEZADOS:
            return wb
    respaldo = ARCHIVO.replace(".xlsx", "_version_anterior.xlsx")
    shutil.copy(ARCHIVO, respaldo)
    print(f"  Aviso: el archivo tenía un formato anterior. Se respaldó en {respaldo}")
    return crear_libro()


def leer_registros(wb=None):
    """Devuelve la lista de registros guardados (sin el encabezado)."""
    if wb is None:
        wb = abrir_libro()
    ws = wb[HOJA_REGISTRO]
    return [fila for fila in ws.iter_rows(min_row=2, values_only=True) if fila[C_NUM]]


def actualizar_hoja_priorizada(wb):
    """Rehace la hoja 'Priorizado' con los registros ordenados y coloreados."""
    if HOJA_PRIORIDAD in wb.sheetnames:
        del wb[HOJA_PRIORIDAD]
    ws = wb.create_sheet(HOJA_PRIORIDAD)
    ws.append(ENCABEZADOS)
    dar_formato_encabezado(ws)
    for fila in ordenar_por_prioridad(leer_registros(wb)):
        ws.append(list(fila))
        color = PatternFill("solid", fgColor=COLORES[fila[C_PRIO]])
        for celda in ws[ws.max_row]:
            celda.fill = color
    ajustar_columnas(ws)


def guardar_solicitud(nombre, dni, telefono, lugar, opcion, detalle):
    """Agrega una solicitud al archivo y devuelve (código, nivel)."""
    tipo, prioridad, nivel = SOLICITUDES[opcion]
    wb = abrir_libro()
    ws = wb[HOJA_REGISTRO]
    ahora = datetime.now()
    numero = len(leer_registros(wb)) + 1
    codigo = generar_codigo(numero, ahora.year)
    ws.append([
        numero, codigo, ahora.strftime("%Y-%m-%d %H:%M:%S"),
        nombre, dni, telefono, lugar, tipo, prioridad, nivel, detalle, ESTADOS[0],
    ])
    ajustar_columnas(ws)
    actualizar_hoja_priorizada(wb)
    wb.save(ARCHIVO)
    return codigo, nivel


def cambiar_estado(codigo, nuevo_estado):
    """Actualiza el estado en el archivo. Devuelve True si encontró el código."""
    wb = abrir_libro()
    registros = leer_registros(wb)
    posicion, _ = buscar_por_codigo(registros, codigo)
    if posicion == -1:
        return False
    wb[HOJA_REGISTRO].cell(row=posicion + 2, column=C_EST + 1, value=nuevo_estado)
    actualizar_hoja_priorizada(wb)
    wb.save(ARCHIVO)
    return True
