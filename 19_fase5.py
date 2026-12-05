"""
Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por semana y clasificación de la jornada laboral.

#Nombre:Edwar Felipe Infante Paipa
#Grupo: 213022_491
#programa: Ingenieria de sistemas
#Curso: Fundamentos de programacion
"""

UMBRAL_HORAS = 40


def calcular_total_y_clasificar(horas_dias):
    """Recibe la lista de horas (Lunes a Viernes) de un recurso.
    Retorna una tupla (total_horas, clasificacion)."""
    total = 0
    for horas in horas_dias:
        total += horas

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_resultados(matriz):
    """Recorre la matriz y muestra el resultado de cada recurso."""
    print("=" * 60)
    print(f"{'Recurso':<15}{'Total horas':<15}{'Clasificación'}")
    print("=" * 60)
    for fila in matriz:
        nombre = fila[0]
        horas_dias = fila[1:]
        total, clasificacion = calcular_total_y_clasificar(horas_dias)
        print(f"{nombre:<15}{total:<15}{clasificacion}")
    print("=" * 60)


def main():
    # Formato: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz = [
        ["Carlos", 8, 9, 8, 10, 8],
        ["Laura", 8, 8, 8, 8, 8],
        ["Andrés", 9, 9, 10, 9, 9],
        ["María", 7, 8, 6, 8, 7],
    ]

    mostrar_resultados(matriz)


if __name__ == "__main__":
    main()
