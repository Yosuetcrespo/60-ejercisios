def seguimiento_rachas():
    print("Ingrese 30 valores (1=cumplió, 0=no cumplió) separados por espacio:")
    entrada = input()
    try:
        dias = [int(x) for x in entrada.split()]
    except ValueError:
        print("Valores inválidos.")
        return
    
    if len(dias) != 30 or any(d not in (0, 1) for d in dias):
        print("Debe ingresar exactamente 30 valores (0 o 1).")
        return
    
    total_cumplidos = sum(dias)
    porcentaje = total_cumplidos / 30 * 100
    
    racha_max_cumplio = 0
    racha_max_incumplio = 0
    actual_c = 0
    actual_i = 0
    
    for d in dias:
        if d == 1:
            actual_c += 1
            actual_i = 0
        else:
            actual_i += 1
            actual_c = 0
        racha_max_cumplio = max(racha_max_cumplio, actual_c)
        racha_max_incumplio = max(racha_max_incumplio, actual_i)
    
    print("\n REPORTE DE HÁBITOS ")
    print(f"Días cumplidos: {total_cumplidos}/30")
    print(f"Porcentaje de éxito: {porcentaje:.1f}%")
    print(f"Racha más larga CUMPLIENDO: {racha_max_cumplio} días")
    print(f"Racha más larga INCUMPLIENDO: {racha_max_incumplio} días")

seguimiento_rachas()