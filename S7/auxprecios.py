# auxprecios.py

# Lista de precios creada de forma independiente
precios = [10.5, 23.0, 15.75, 8.99, 45.0, 12.5]

# Si se desea iniciar con una lista vacía, descomentar la siguiente línea
# precios  = []

def obtener_precios():
    """Devuelve la lista de precios"""
    return precios

def precio_maximo():
    try:
        if not precios:
            raise ValueError("La lista de precios está vacía.")
        maximo = max(precios)
    except ValueError as e:
        print(f"Error: {e}")
        return None
    else:
        return maximo
    finally:
        print("Ejecución de precio_maximo finalizada.")

def precio_minimo():
    try:
        if not precios:
            raise ValueError("La lista de precios está vacía.")
        minimo = min(precios)
    except ValueError as e:
        print(f"Error: {e}")
        return None
    else:
        return minimo
    finally:
        print("Ejecución de precio_minimo finalizada.")

def precio_promedio():
    try:
        if not precios:
            raise ValueError("La lista de precios está vacía.")
        promedio = sum(precios) / len(precios)
    except ValueError as e:
        print(f"Error: {e}")
        return None
    else:
        return round(promedio, 2)
    finally:
        print("Ejecución de precio_promedio finalizada.")
