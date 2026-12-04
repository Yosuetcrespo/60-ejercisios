def clasificar_triangulo():
    try:
        a = float(input("Lado a: "))
        b = float(input("Lado b: "))
        c = float(input("Lado c: "))
    except ValueError:
        print("Datos inválidos.")
        return

    if a <= 0 or b <= 0 or c <= 0:
        print(" Los lados deben ser positivos.")
        return

    if not (a + b > c and a + c > b and b + c > a):
        print(" Los lados NO forman un triángulo.")
        return

    if a == b == c:
        tipo_lados = "Equilátero"
    elif a == b or a == c or b == c:
        tipo_lados = "Isósceles"
    else:
        tipo_lados = "Escaleno"

    lados = sorted([a, b, c])
    x, y, z = lados
    if abs(x**2 + y**2 - z**2) < 1e-9:
        tipo_angulo = "Rectángulo"
    elif x**2 + y**2 > z**2:
        tipo_angulo = "Acutángulo"
    else:
        tipo_angulo = "Obtusángulo"

    print(f"\n Triángulo válido")
    print(f"  Por lados:    {tipo_lados}")
    print(f"  Por ángulos:  {tipo_angulo}")

clasificar_triangulo()