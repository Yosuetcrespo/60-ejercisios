
import math

temperaturas = []

for i in range(15):
    temperatura = float(input(f"Ingrese la temperatura {i + 1}: "))
    temperaturas.append(temperatura)

promedio = sum(temperaturas) / len(temperaturas)

suma = 0

for temperatura in temperaturas:
    suma += (temperatura - promedio) ** 2

varianza = suma / len(temperaturas)
desviacion = math.sqrt(varianza)

print("\n--- RESULTADOS ---")
print(f"Promedio: {promedio:.2f} °C")
print(f"Desviación estándar: {desviacion:.2f} °C")

print("\nLecturas anómalas:")

hay_anomalias = False

for i in range(len(temperaturas)):
    if abs(temperaturas[i] - promedio) > 2.5 * desviacion:
        print(f"Lectura {i + 1}: {temperaturas[i]} °C")
        hay_anomalias = True

if not hay_anomalias:
    print("No se encontraron anomalías.")
