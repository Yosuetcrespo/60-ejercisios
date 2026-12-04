def analisis_meteorologico():
    ciudades = ["Bogotá", "Medellín", "Cali", "Barranquilla"]
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
    
    print("Ingrese las temperaturas máximas diarias (4 ciudades x 7 días):")
    matriz = []
    for i, ciudad in enumerate(ciudades):
        fila = []
        for j, dia in enumerate(dias):
            while True:
                try:
                    val = float(input(f"  {ciudad} - {dia}: "))
                    fila.append(val)
                    break
                except ValueError:
                    print("  Valor inválido.")
        matriz.append(fila)
    
    promedios = []
    for i, ciudad in enumerate(ciudades):
        prom = sum(matriz[i]) / len(matriz[i])
        promedios.append((ciudad, prom))
    
    print("\n PROMEDIOS SEMANALES POR CIUDAD ")
    for ciudad, prom in promedios:
        print(f"  {ciudad:15s}: {prom:.2f} °C")
    
    max_temp = -float("inf")
    max_ciudad = ""
    max_dia = ""
    for i in range(len(ciudades)):
        for j in range(len(dias)):
            if matriz[i][j] > max_temp:
                max_temp = matriz[i][j]
                max_ciudad = ciudades[i]
                max_dia = dias[j]
    
    print(f"\nTemperatura más alta: {max_temp:.2f} °C")
    print(f"  Ocurrió en {max_ciudad} el día {max_dia}")
    
    ciudad_baja, prom_bajo = min(promedios, key=lambda x: x[1])
    print(f"\nCiudad con promedio más bajo: {ciudad_baja} ({prom_bajo:.2f} °C)")
    
    print("\n MATRIZ DE TEMPERATURAS")
    print(f"{'Ciudad':15s}", end="")
    for dia in dias:
        print(f"{dia:>8s}", end="")
    print()
    for i, ciudad in enumerate(ciudades):
        print(f"{ciudad:15s}", end="")
        for j in range(len(dias)):
            print(f"{matriz[i][j]:>8.1f}", end="")
        print()

analisis_meteorologico()