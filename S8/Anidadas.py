import requests

class GestorPeliculas:
    def __init__(self, api_key):
        self.peliculas = []
        self.api_key = api_key # He borrado mi key pero puedes añadir una aqui https://developer.themoviedb.org/docs/getting-started

    def buscar_tmdb(self, titulo):
        """Busca película en TMDB y devuelve rating y director"""
        url = f"https://api.themoviedb.org/3/search/movie?api_key={self.api_key}&query={titulo}" 
        resp = requests.get(url).json()
        if not resp["results"]:
            raise ValueError("Película no encontrada en TMDB")
        
        movie_id = resp["results"][0]["id"]
        rating = resp["results"][0]["vote_average"]

        # Obtener director
        credits_url = f"https://api.themoviedb.org/3/movie/{movie_id}/credits?api_key={self.api_key}"
        credits = requests.get(credits_url).json()
        director = None
        for crew in credits["crew"]:
            if crew["job"] == "Director":
                director = crew["name"]
                break

        return rating, director

    def crear(self, titulo, estado):
        if not titulo or not estado:
            raise ValueError("Título y estado no pueden estar vacíos")
        if estado not in ["Vista", "Pendiente"]:
            raise ValueError("Estado debe ser 'Vista' o 'Pendiente'")
        if any(p["titulo"].lower() == titulo.lower() for p in self.peliculas):
            raise ValueError("Película duplicada")

        rating, director = self.buscar_tmdb(titulo)
        pelicula = {
            "titulo": titulo,
            "estado": estado,
            "rating": rating,
            "director": director
        }
        self.peliculas.append(pelicula)
        print(f"✅ Película '{titulo}' añadida correctamente.")

    def leer(self):
        if not self.peliculas:
            print("No hay películas registradas.")
            return
        for p in self.peliculas:
            print(f"{p['titulo']} | Estado: {p['estado']} | Rating: {p['rating']} | Director: {p['director']}")

    def actualizar(self, titulo, nuevo_estado=None):
        for p in self.peliculas:
            if p["titulo"].lower() == titulo.lower():
                if nuevo_estado:
                    if nuevo_estado not in ["Vista", "Pendiente"]:
                        raise ValueError("Estado inválido")
                    p["estado"] = nuevo_estado
                print(f"🔄 Película '{titulo}' actualizada.")
                return
        raise ValueError("Película no encontrada")

    def eliminar(self, titulo):
        for p in self.peliculas:
            if p["titulo"].lower() == titulo.lower():
                self.peliculas.remove(p)
                print(f"🗑️ Película '{titulo}' eliminada.")
                return
        raise ValueError("Película no encontrada")

    def estadisticas(self):
        if not self.peliculas:
            print("No hay películas registradas.")
            return
        vistas = sum(1 for p in self.peliculas if p["estado"] == "Vista")
        pendientes = sum(1 for p in self.peliculas if p["estado"] == "Pendiente")
        promedio_rating = sum(p["rating"] for p in self.peliculas) / len(self.peliculas)
        print(f"📊 Total: {len(self.peliculas)} | Vistas: {vistas} | Pendientes: {pendientes} | Promedio rating: {promedio_rating:.2f}")


# ------------------ MENÚ INTERACTIVO ------------------
def menu():
    API_KEY = "TU_API_KEY_DE_TMDB"  # reemplaza con tu clave de TMDB
    gestor = GestorPeliculas(API_KEY)

    while True:
        print("\n--- MENÚ DE PELÍCULAS ---")
        print("1. Añadir película")
        print("2. Listar películas")
        print("3. Actualizar estado")
        print("4. Eliminar película")
        print("5. Ver estadísticas")
        print("6. Salir")

        opcion = input("Selecciona una opción: ")

        try:
            if opcion == "1":
                titulo = input("Título de la película: ")
                estado = input("Estado (Vista/Pendiente): ")
                gestor.crear(titulo, estado)
            elif opcion == "2":
                gestor.leer()
            elif opcion == "3":
                titulo = input("Título de la película a actualizar: ")
                nuevo_estado = input("Nuevo estado (Vista/Pendiente): ")
                gestor.actualizar(titulo, nuevo_estado)
            elif opcion == "4":
                titulo = input("Título de la película a eliminar: ")
                gestor.eliminar(titulo)
            elif opcion == "5":
                gestor.estadisticas()
            elif opcion == "6":
                print("👋 Saliendo del programa...")
                break
            else:
                print("❌ Opción inválida, intenta de nuevo.")
        except Exception as e:
            print(f"⚠️ Error: {e}")


if __name__ == "__main__":
    menu()
