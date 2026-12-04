# [nombre, lunes, martes, miércoles, jueves, viernes]
horas_trabajadas = [
    ["ana", 9, 5, 6, 8, 4],
    ["paola", 11, 11, 12, 9, 10],
    ["maria", 8, 8, 8, 8, 8],
    ["alejandro", 11, 8, 10, 9, 8]
]

def calcular_jornada(fila):  # Recibe una lista y devuelve total de horas y clasificacion
    total = 0  # acumulador: arranca en 0 para que la suma no se altere, y se reinicia con cada colaborador
    # Empieza en 1 para omitir el nombre y en 6 no se incluye, por eso el último índice es el 5 (viernes)
    for i in range(1, 6):  
        total = total + fila[i]

    if total > 40:  # Más de 40 es sobretiempo, y 40 exacto es estándar
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion

for colaborador in horas_trabajadas:  # Recorre toda la matriz para tener el nombre y sus horas y la clasificacion
    horas, clasificacion = calcular_jornada(colaborador)
    print(f"{colaborador[0]} - Total: {horas} horas - {clasificacion}")