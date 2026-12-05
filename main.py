"""
main.py - Punto de entrada del sistema Mesa de Partes Digital - Salud.
Grupo 07 - Fundamentos de Programación (CIIN1205P) - UPN

Ejecutar:  python main.py      (en Google Colab:  %run main.py)
"""
from config import TELEFONOS_EMERGENCIA

# opción del menú: (texto, función que se ejecuta)
OPCIONES = {

}


def menu():
    while True:
        print("\n" + "=" * 45)
        print("   MESA DE PARTES DIGITAL - SALUD")
        print("=" * 45)
        for clave, (texto, _) in OPCIONES.items():
            print(f"  {clave}. {texto}")
        print("  (Sistema en construcción: aún no hay opciones)")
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
    menu()
