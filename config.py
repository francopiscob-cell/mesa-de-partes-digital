"""
config.py - Constantes del sistema Mesa de Partes Digital - Salud.
Centralizar los datos fijos aquí evita repetirlos en cada módulo.
"""

HOJA_REGISTRO = "Solicitudes"
HOJA_PRIORIDAD = "Priorizado"

ENCABEZADOS = [
    "N°", "Código", "Fecha y hora", "Nombre", "DNI", "Teléfono", "Lugar",
    "Tipo de solicitud", "Prioridad", "Nivel", "Detalle", "Estado",
]
# Posición de cada columna dentro de un registro (evita usar "números mágicos")
(C_NUM, C_COD, C_FECHA, C_NOMBRE, C_DNI, C_TEL, C_LUGAR,
 C_TIPO, C_PRIO, C_NIVEL, C_DET, C_EST) = range(len(ENCABEZADOS))

# opción del menú: (nombre del trámite, prioridad numérica, nivel)  -> 1 = más grave
SOLICITUDES = {
    "1": ("Solicitud de Atención Médica", 1, "CRÍTICA"),
    "2": ("Solicitud de Despacho de Ambulancia", 1, "CRÍTICA"),
    "3": ("Solicitud de Abastecimiento de Medicamentos", 2, "MEDIA"),
    "4": ("Solicitud de Soporte a Establecimientos de Salud", 3, "NORMAL"),
}
COLORES = {1: "F8CBAD", 2: "FFE699", 3: "C6E0B4"}  # rojo, amarillo, verde suave
ESTADOS = ["Pendiente", "En atención", "Atendido"]
PREFIJO_CODIGO = "MP"

TELEFONOS_EMERGENCIA = (
    "\n  >>> TELÉFONOS DE EMERGENCIA <<<\n"
    "      Emergencias de salud: 117\n"
    "      SAMU Lima:            106  (desde celular: +51 106)\n"
)
