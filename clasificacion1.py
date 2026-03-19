#ALGORITMO
import random
#VALORES 
print("SEPARARLOS EN GRUPOS GRUPO 1 PEQUEÑOS Y GRUPO 2 MAYORES")
print("=======================================================")
# datos
datos = [1, 2, 10, 12]

# elegir centroides aleatorios
centro1 = random.choice(datos)
centro2 = random.choice(datos)

print("Centros iniciales:")
print("Centro1:", centro1)
print("Centro2:", centro2)

# iteraciones
for iteracion in range(5):
    print(f"\n--- Iteración {iteracion + 1} ---")

    grupo1 = []
    grupo2 = []

    # asignar a grupos
    for dato in datos:
        distancia1 = abs(dato - centro1)
        distancia2 = abs(dato - centro2)

        if distancia1 < distancia2:
            grupo1.append(dato)
        else:
            grupo2.append(dato)

    print("Grupo 1:", grupo1)
    print("Grupo 2:", grupo2)

    # recalcular centroides
    if len(grupo1) > 0:
        centro1 = sum(grupo1) / len(grupo1)

    if len(grupo2) > 0:
        centro2 = sum(grupo2) / len(grupo2)

    print("Nuevo centro1:", centro1)
    print("Nuevo centro2:", centro2)