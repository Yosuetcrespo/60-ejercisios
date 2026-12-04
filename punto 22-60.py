def evaluar_credito():
    try:
        salario = float(input("Salario mensual: $"))
        endeudamiento = float(input("Nivel de endeudamiento (% de ingresos): "))
        edad = int(input("Edad: "))
        antecedentes = input("¿Antecedentes crediticios positivos? (S/N): ").strip().upper()
    except ValueError:
        print("Datos inválidos.")
        return
    
    if salario < 0 or not (0 <= endeudamiento <= 100) or edad < 0:
        print("Valores fuera de rango.")
        return
    
    puntos = {}
    
    puntos["Salario"] = 30 if salario > 4000000 else 0
    
    puntos["Endeudamiento"] = 30 if endeudamiento < 30 else 0
    
    puntos["Antecedentes"] = 25 if antecedentes == "S" else 0
    
    puntos["Edad"] = 15 if edad > 25 else 0
    
    total = sum(puntos.values())
    
    if total > 80:
        clasificacion = "APROBADO"
    elif total >= 50:
        clasificacion = "REVISIÓN MANUAL"
    else:
        clasificacion = "RECHAZADO"
    
    print("\nDESGLOSE DE PUNTAJE")
    for categoria, pts in puntos.items():
        print(f"  {categoria:15s}: {pts} pts")
    print(f"  {'TOTAL':15s}: {total}/100 pts")
    print(f"\nClasificación: {clasificacion}")

evaluar_credito()