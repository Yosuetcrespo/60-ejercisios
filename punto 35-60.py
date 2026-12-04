def procesar_notas():
    notas = []
    print("Ingrese notas (0-5) o 'fin' para terminar:")
    while True:
        entrada = input("Nota: ").strip().lower()
        if entrada == "fin":
            break
        try:
            n = float(entrada)
            if 0 <= n <= 5:
                notas.append(n)
            else:
                print("Nota fuera de rango.")
        except ValueError:
            print("Valor inválido.")

    if not notas:
        print("No se ingresaron notas.")
        return

    notas_ord = sorted(notas)
    n = len(notas)
    promedio = sum(notas) / n
    mediana = (notas_ord[n//2] if n % 2 else
               (notas_ord[n//2 - 1] + notas_ord[n//2]) / 2)
    varianza = sum((x - promedio)**2 for x in notas) / n
    desv = varianza ** 0.5

    print(f"\n ESTADÍSTICAS")
    print(f"Cantidad: {n}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Mediana:  {mediana:.2f}")
    print(f"Máximo:   {max(notas):.2f}")
    print(f"Mínimo:   {min(notas):.2f}")
    print(f"Desv. estándar: {desv:.2f}")

    rangos = [(0,1), (1,2), (2,3), (3,4), (4,5.01)]
    print("\nHistograma por rangos:")
    for lo, hi in rangos:
        count = sum(1 for x in notas if lo <= x < hi)
        print(f"  [{lo:.0f}-{hi:.0f}): {'█'*count} ({count})")

    aprob = sum(1 for x in notas if x >= 3.0)
    print(f"\nAprobados: {aprob} ({aprob/n*100:.1f}%)")
    print(f"Reprobados: {n-aprob} ({(n-aprob)/n*100:.1f}%)")

procesar_notas()