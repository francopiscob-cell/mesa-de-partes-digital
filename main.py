"""
main.py - Punto de entrada del sistema Mesa de Partes Digital - Salud.
Grupo 07 - Fundamentos de Programación (CIIN1205P) - UPN

Ejecutar:  python main.py      (en Google Colab:  %run main.py)
"""
import archivo
import interfaz
from config import TELEFONOS_EMERGENCIA
from pruebas import ejecutar_pruebas

# opción del menú: (texto, función que se ejecuta)
OPCIONES = {
    "1": ("Registrar nueva solicitud", interfaz.registrar),
    "2": ("Buscar expediente (código o DNI)", interfaz.buscar),
    "3": ("Ver solicitudes priorizadas", interfaz.ver_priorizadas),
    "4": ("Actualizar estado de un expediente", interfaz.actualizar_estado),
    "5": ("Ejecutar casos de prueba", ejecutar_pruebas),
}


def menu():
    while True:
        print("\n" + "=" * 45)
        print("   MESA DE PARTES DIGITAL - SALUD")
        print("=" * 45)
        for clave, (texto, _) in OPCIONES.items():
            print(f"  {clave}. {texto}")
        print("  0. Salir")
        print(TELEFONOS_EMERGENCIA)
        op = input("Opción: ").strip()
        if op == "0":
            print("Hasta luego. ¡Cuídese!")
            break
        if op in OPCIONES:
            OPCIONES[op][1]()
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    archivo.configurar_ruta_archivo()
    menu()
