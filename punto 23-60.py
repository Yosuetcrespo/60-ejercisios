import math

def area_perimetro_circulo():
    r = float(input("Radio: "))
    return math.pi * r**2, 2 * math.pi * r

def area_perimetro_triangulo():
    a = float(input("Lado a: "))
    b = float(input("Lado b: "))
    c = float(input("Lado c: "))
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return area, a + b + c

def area_perimetro_rectangulo():
    base = float(input("Base: "))
    altura = float(input("Altura: "))
    return base * altura, 2 * (base + altura)

def area_perimetro_trapecio():
    b_mayor = float(input("Base mayor: "))
    b_menor = float(input("Base menor: "))
    altura = float(input("Altura: "))
    lado1 = float(input("Lado no paralelo 1: "))
    lado2 = float(input("Lado no paralelo 2: "))
    area = ((b_mayor + b_menor) / 2) * altura
    perimetro = b_mayor + b_menor + lado1 + lado2
    return area, perimetro

def main_geometria():
    print("CALCULADORA GEOMÉTRICA 2D")
    print("1. Círculo")
    print("2. Triángulo")
    print("3. Rectángulo")
    print("4. Trapecio")
    opcion = input("Opción: ")
    
    try:
        if opcion == "1":
            area, per = area_perimetro_circulo()
        elif opcion == "2":
            area, per = area_perimetro_triangulo()
        elif opcion == "3":
            area, per = area_perimetro_rectangulo()
        elif opcion == "4":
            area, per = area_perimetro_trapecio()
        else:
            print("Opción inválida.")
            return
        print(f"\nÁrea:      {area:.4f}")
        print(f"Perímetro: {per:.4f}")
    except ValueError:
        print("Datos inválidos.")

main_geometria()