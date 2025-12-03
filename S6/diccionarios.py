import csv

# Diccionario de libros: clave = título, valor = diccionario con autor y disponibilidad
biblioteca = {
    "Cien años de soledad": {"autor": "Gabriel García Márquez", "disponible": False},
    "Don Quijote de la Mancha": {"autor": "Miguel de Cervantes", "disponible": True},
    "La sombra del viento": {"autor": "Carlos Ruiz Zafón", "disponible": True},
    "El amor en los tiempos del cólera": {"autor": "Gabriel García Márquez", "disponible": False},
    "Rayuela": {"autor": "Julio Cortázar", "disponible": True}
}

# 1. Calcular métrica: % de libros en préstamo
total_libros = len(biblioteca)
prestados = sum(1 for datos in biblioteca.values() if not datos["disponible"])
porcentaje_prestados = (prestados / total_libros) * 100

print(f"Total de libros: {total_libros}")
print(f"Libros prestados: {prestados} ({porcentaje_prestados:.2f}%)\n")

# 2. Recorrer claves y valores con un bucle for
print("Listado de libros en la biblioteca:")
for titulo, datos in biblioteca.items():
    estado = "Disponible" if datos["disponible"] else "Prestado"
    print(f"- {titulo} | Autor: {datos['autor']} | Estado: {estado}")

# 3. Filtro para ordenarlos alfabéticamente por título
print("\nLibros ordenados por título:")
for titulo in sorted(biblioteca.keys()):
    print(f"- {titulo}")

# 4. Filtro para ordenarlos por autor
print("\nLibros ordenados por autor:")
for titulo, datos in sorted(biblioteca.items(), key=lambda x: x[1]["autor"]):
    print(f"- {titulo} | Autor: {datos['autor']}")

# 5. Exportación a CSV
with open("biblioteca.csv", mode="w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow(["Título", "Autor", "Disponible"])
    for titulo, datos in biblioteca.items():
        escritor.writerow([titulo, datos["autor"], "Sí" if datos["disponible"] else "No"])

print("\nDatos exportados a 'biblioteca.csv'")

def cargar_biblioteca(nombre_archivo="biblioteca.csv"):
    biblioteca = {}
    try:
        with open(nombre_archivo, mode="r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                titulo = fila["Título"]
                biblioteca[titulo] = {
                    "autor": fila["Autor"],
                    "disponible": True if fila["Disponible"] == "Sí" else False
                }
    except FileNotFoundError:
        print("No se encontró el archivo, se creará uno nuevo.")
    return biblioteca

def guardar_biblioteca(biblioteca, nombre_archivo="biblioteca.csv"):
    with open(nombre_archivo, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["Título", "Autor", "Disponible"])
        for titulo, datos in biblioteca.items():
            escritor.writerow([titulo, datos["autor"], "Sí" if datos["disponible"] else "No"])

# --- Operaciones CRUD ---
def insertar_libro(biblioteca):
    titulo = input("Título del libro: ")
    autor = input("Autor: ")
    disponible = input("¿Está disponible? (s/n): ").lower() == "s"
    biblioteca[titulo] = {"autor": autor, "disponible": disponible}
    print(f"Libro '{titulo}' insertado correctamente.")

def modificar_libro(biblioteca):
    titulo = input("Título del libro a modificar: ")
    if titulo in biblioteca:
        nuevo_autor = input("Nuevo autor (dejar vacío para no cambiar): ")
        nuevo_estado = input("¿Está disponible? (s/n, dejar vacío para no cambiar): ")
        if nuevo_autor:
            biblioteca[titulo]["autor"] = nuevo_autor
        if nuevo_estado:
            biblioteca[titulo]["disponible"] = True if nuevo_estado.lower() == "s" else False
        print(f"Libro '{titulo}' modificado correctamente.")
    else:
        print("Ese libro no existe en la biblioteca.")

def eliminar_libro(biblioteca):
    titulo = input("Título del libro a eliminar: ")
    if titulo in biblioteca:
        del biblioteca[titulo]
        print(f"Libro '{titulo}' eliminado correctamente.")
    else:
        print("Ese libro no existe en la biblioteca.")

def listar_libros(biblioteca):
    print("\nListado de libros:")
    for titulo, datos in biblioteca.items():
        estado = "Disponible" if datos["disponible"] else "Prestado"
        print(f"- {titulo} | Autor: {datos['autor']} | Estado: {estado}")

def calcular_metricas(biblioteca):
    total = len(biblioteca)
    prestados = sum(1 for datos in biblioteca.values() if not datos["disponible"])
    porcentaje = (prestados / total * 100) if total > 0 else 0
    print(f"\nTotal de libros: {total}")
    print(f"Libros prestados: {prestados} ({porcentaje:.2f}%)")

def ordenar_por_titulo(biblioteca):
    print("\nLibros ordenados por título:")
    for titulo in sorted(biblioteca.keys()):
        print(f"- {titulo}")

def ordenar_por_autor(biblioteca):
    print("\nLibros ordenados por autor:")
    for titulo, datos in sorted(biblioteca.items(), key=lambda x: x[1]["autor"]):
        print(f"- {titulo} | Autor: {datos['autor']}")

# --- Menú principal ---
def menu():
    biblioteca = cargar_biblioteca()
    while True:
        print("\n--- MENÚ BIBLIOTECA ---")
        print("1. Insertar libro")
        print("2. Modificar libro")
        print("3. Eliminar libro")
        print("4. Listar libros")
        print("5. Calcular métricas")
        print("6. Ordenar por título")
        print("7. Ordenar por autor")
        print("8. Guardar y salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            insertar_libro(biblioteca)
        elif opcion == "2":
            modificar_libro(biblioteca)
        elif opcion == "3":
            eliminar_libro(biblioteca)
        elif opcion == "4":
            listar_libros(biblioteca)
        elif opcion == "5":
            calcular_metricas(biblioteca)
        elif opcion == "6":
            ordenar_por_titulo(biblioteca)
        elif opcion == "7":
            ordenar_por_autor(biblioteca)
        elif opcion == "8":
            guardar_biblioteca(biblioteca)
            print("Cambios guardados. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida, intente de nuevo.")

# --- Ejecutar programa ---
if __name__ == "__main__":
    menu()