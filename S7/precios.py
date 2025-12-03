# precios.py

import auxprecios

def mostrar_menu():
    print("\n--- MENÚ DE PRECIOS ---")
    print("1. Mostrar lista de precios")
    print("2. Mostrar precio máximo")
    print("3. Mostrar precio mínimo")
    print("4. Mostrar precio promedio")
    print("5. Salir")

def ejecutar():
    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción: "))
            if opcion < 1 or opcion > 5:
                raise ValueError("Opción fuera de rango.")
        except ValueError as e:
            print(f"Error: {e}")
        else:
            if opcion == 1:
                print("Lista de precios:", auxprecios.obtener_precios())
            elif opcion == 2:
                print("Precio máximo:", auxprecios.precio_maximo())
            elif opcion == 3:
                print("Precio mínimo:", auxprecios.precio_minimo())
            elif opcion == 4:
                print("Precio promedio:", auxprecios.precio_promedio())
            elif opcion == 5:
                print("Saliendo del programa...")
                break
        finally:
            print("Fin de la iteración del menú.\n")

if __name__ == "__main__":
    ejecutar()
