def es_bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)

def dias_del_mes(mes, anio):
    dias = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if mes == 2 and es_bisiesto(anio):
        return 29
    return dias[mes - 1]

def a_dias_julianos(d, m, a):
    total = 0
    for anio in range(1, a):
        total += 366 if es_bisiesto(anio) else 365
    for mes in range(1, m):
        total += dias_del_mes(mes, a)
    total += d
    return total

def dias_entre_fechas():
    try:
        print("Fecha 1:")
        d1 = int(input("  Día: "))
        m1 = int(input("  Mes: "))
        a1 = int(input("  Año: "))
        print("Fecha 2:")
        d2 = int(input("  Día: "))
        m2 = int(input("  Mes: "))
        a2 = int(input("  Año: "))
    except ValueError:
        print("Datos inválidos.")
        return
    
    for d, m, a in [(d1, m1, a1), (d2, m2, a2)]:
        if not (1 <= m <= 12) or not (1 <= d <= dias_del_mes(m, a)) or a < 1:
            print("Fecha inválida.")
            return
    
    j1 = a_dias_julianos(d1, m1, a1)
    j2 = a_dias_julianos(d2, m2, a2)
    print(f"\nDiferencia: {abs(j2 - j1)} días")

dias_entre_fechas()