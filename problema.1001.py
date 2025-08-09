def obtener_notas():
    """Solicita tres notas al usuario y las devuelve como una lista de floats."""
    notas = []
    for i in range(1, 4):
        nota = float(input(f"Ingrese la nota {i}: "))
        notas.append(nota)
    return notas

def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas."""
    return sum(notas) / len(notas)

def mostrar_resultado(promedio):
    """Muestra si el alumno aprobó según el promedio."""
    # Consideramos aprobado si el promedio es mayor o igual a 6
    if promedio >= 6:
        print(f"Promedio: {promedio:.2f} → ¡Aprobado! ")
    else:
        print(f"Promedio: {promedio:.2f} → Reprobado ")

# --- Flujo principal del programa ---
notas = obtener_notas()              # Paso 1: Recolectar datos
promedio = calcular_promedio(notas) # Paso 2: Procesar datos
mostrar_resultado(promedio)         # Paso 3: Mostrar salida