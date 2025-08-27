estudiantes = [
    {"nombre": "Juan", "nota": [5.7, 6.0, 7.0]},
    {"nombre": "Ana", "nota": [4.0, 5.0, 6.0]},
    {"nombre": "Pedro", "nota": [3.0, 5.0, 4.5]},
    {"nombre": "Lucía", "nota": [6.3, 6.8, 7.0]},
    {"nombre": "Carlos", "nota": [4.5, 4.8, 5.2]},
    {"nombre": "María", "nota": [5.9, 6.1, 6.7]},
    {"nombre": "Andrés", "nota": [3.5, 4.0, 4.2]},
    {"nombre": "Sofía", "nota": [6.9, 6.5, 6.8]},
    {"nombre": "Daniel", "nota": [5.0, 5.5, 6.0]},
    {"nombre": "Valentina", "nota": [6.0, 6.3, 6.5]},
    {"nombre": "Luis", "nota": [2.5, 3.0, 4.0]},
    {"nombre": "Camila", "nota": [6.2, 6.5, 7.0]},
    {"nombre": "Javier", "nota": [4.0, 4.5, 4.8]},
    {"nombre": "Martina", "nota": [5.5, 5.8, 6.0]},
    {"nombre": "Felipe", "nota": [3.8, 4.1, 4.5]},
    {"nombre": "Antonia", "nota": [6.6, 6.7, 6.9]},
    {"nombre": "Tomás", "nota": [5.1, 5.4, 5.6]},
    {"nombre": "Isidora", "nota": [6.0, 6.2, 6.4]},
    {"nombre": "Mateo", "nota": [4.2, 4.5, 5.0]},
    {"nombre": "Emilia", "nota": [6.7, 6.9, 7.0]},
    {"nombre": "Diego", "nota": [3.7, 4.0, 4.3]},
    {"nombre": "Josefa", "nota": [5.8, 6.0, 6.2]},
    {"nombre": "Benjamín", "nota": [2.8, 3.2, 3.6]},
    {"nombre": "Florencia", "nota": [6.5, 6.7, 6.8]},
    {"nombre": "Agustín", "nota": [4.9, 5.1, 5.4]},
    {"nombre": "Renata", "nota": [5.6, 5.9, 6.0]},
    {"nombre": "Sebastián", "nota": [3.5, 3.9, 4.2]},
    {"nombre": "Trinidad", "nota": [6.3, 6.6, 6.9]},
    {"nombre": "Maximiliano", "nota": [4.0, 4.2, 4.5]},
    {"nombre": "Amanda", "nota": [6.1, 2.0, 6.6]},
]

promedio_notas = []
promedio_max = [0]
promedio_min = [7.0]

for Estudiante in estudiantes:
    promedio = sum(Estudiante["nota"]) / len(Estudiante["nota"])
    promedio_notas.append({"nombre": Estudiante["nombre"], "promedio": promedio})

# Encontrar el promedio más alto y más bajo
for Estudiante in promedio_notas:
    if Estudiante["promedio"] > promedio_max[0]:
        promedio_max = [Estudiante["promedio"], Estudiante["nombre"]]
    if Estudiante["promedio"] < promedio_min[0]:
        promedio_min = [Estudiante["promedio"], Estudiante["nombre"]]

for Estudiante in promedio_notas:
    print(f"El promedio de {Estudiante['nombre']} es {Estudiante['promedio']:.2f}")
print("\n")
print(f"El estudiante con el promedio más alto es {promedio_max[1]} con un promedio de {promedio_max[0]:.2f}")
print(f"El estudiante con el promedio más bajo es {promedio_min[1]} con un promedio de {promedio_min[0]:.2f}")

# Cuantos estudiantes aprobaron todas sus notas
aprobados = 0
for Estudiante in estudiantes:
    if all(nota >= 4.0 for nota in Estudiante["nota"]):
        aprobados += 1
print(f"\nCantidad de estudiantes que aprobaron todas sus notas: {aprobados}")

# La nota mas frecuente
todas_las_notas = []
for Estudiante in estudiantes:
    for nota in Estudiante["nota"]:
        todas_las_notas.append(nota)

nota_frecuente = max(set(todas_las_notas), key=todas_las_notas.count)
print(f"\nLa nota más frecuente es: {nota_frecuente}")

# Porcentaje de estudiantes tiene al menos una nota bajo 4.0
estudiantes_con_nota_baja = 0
for Estudiante in estudiantes:
    if any(nota < 4.0 for nota in Estudiante["nota"]):
        estudiantes_con_nota_baja += 1

porcentaje_nota_baja = (estudiantes_con_nota_baja / len(estudiantes)) * 100
print(f"\nPorcentaje de estudiantes con al menos una nota bajo 4.0: {porcentaje_nota_baja:.2f}%")

# Listado ordenado de estudiantes segun su promedio
promedio_notas_ordenado = []
for Estudiante in promedio_notas:
    promedio_notas_ordenado.append((Estudiante["nombre"], Estudiante["promedio"]))

promedio_notas_ordenado.sort(key=lambda x: x[1], reverse=True)

print("\nListado ordenado de estudiantes según su promedio:")
for nombre, promedio in promedio_notas_ordenado:
    print(f"{nombre} ({promedio:.2f})")