from datetime import date

def es_bisiesto(a):
    return (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0)

def dias_mes(m, a):
    d = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if m == 2 and es_bisiesto(a):
        return 29
    return d[m-1]

def validar_fecha(d, m, a):
    return 1 <= m <= 12 and 1 <= d <= dias_mes(m, a) and 1900 <= a <= 2100

def edad_exacta(fn, fa):
    anios = fa.year - fn.year
    meses = fa.month - fn.month
    dias = fa.day - fn.day
    if dias < 0:
        meses -= 1
        dias += dias_mes(fa.month - 1 or 12, fa.year)
    if meses < 0:
        anios -= 1
        meses += 12
    return anios, meses, dias

def main_edad():
    try:
        d, m, a = map(int, input("Fecha nacimiento (dd/mm/aaaa): ").split("/"))
    except ValueError:
        print("Formato inválido.")
        return
    if not validar_fecha(d, m, a):
        print(" Fecha inválida.")
        return

    hoy = date.today()
    fa = date(hoy.year, hoy.month, hoy.day)
    fn = date(a, m, d)
    if fn > fa:
        print("La fecha de nacimiento no puede ser futura.")
        return

    anios, meses, dias = edad_exacta(fn, fa)
    print(f"\nEdad exacta: {anios} años, {meses} meses y {dias} días.")

main_edad()