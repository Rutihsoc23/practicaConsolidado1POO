# main.py
# Menú principal que integra los 3 ejercicios en un solo proyecto.
from ejercicio1_planeta import ejecutar_ejercicio1
from ejercicio2_automovil import ejecutar_ejercicio2
from ejercicio3_cuenta_bancaria import ejecutar_ejercicio3

def menu_principal():
    while True:
        print("\n=== Proyecto: Práctica Consolidada - Construcción de Software ===")
        print("1. Ejercicio 1: Clase Planeta")
        print("2. Ejercicio 2: Clase Automóvil")
        print("3. Ejercicio 3: Cuentas Bancarias (Herencia)")
        print("4. Salir")
        opcion = input("Seleccione una opción (1-4): ").strip()
        if opcion == "1":
            ejecutar_ejercicio1()
        elif opcion == "2":
            ejecutar_ejercicio2()
        elif opcion == "3":
            ejecutar_ejercicio3()
        elif opcion == "4":
            print("Saliendo. ¡Éxitos en la entrega!")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    menu_principal()
