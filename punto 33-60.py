def decimal_a_base(n, base):
    if n == 0:
        return "0"
    digitos = "0123456789ABCDEF"
    resultado = ""
    while n > 0:
        resultado = digitos[n % base] + resultado
        n //= base
    return resultado

def base_a_decimal(cadena, base):
    digitos = "0123456789ABCDEF"
    cadena = cadena.upper()
    total = 0
    for c in cadena:
        if c not in digitos or digitos.index(c) >= base:
            raise ValueError(f"Dígito '{c}' inválido para base {base}")
        total = total * base + digitos.index(c)
    return total

def conversor_bases():
    while True:
        print("\n1. Decimal → Base")
        print("2. Base → Decimal")
        print("3. Salir")
        op = input("Opción: ")

        if op == "1":
            try:
                n = int(input("Número decimal: "))
                base = int(input("Base destino (2, 8, 16): "))
                if base not in (2, 8, 16):
                    print("Base no soportada.")
                    continue
                print(f"Resultado: {decimal_a_base(n, base)}")
            except ValueError:
                print("Datos inválidos.")
        elif op == "2":
            try:
                cadena = input("Número en base origen: ")
                base = int(input("Base origen (2, 8, 16): "))
                if base not in (2, 8, 16):
                    print("Base no soportada.")
                    continue
                print(f"Resultado decimal: {base_a_decimal(cadena, base)}")
            except ValueError as e:
                print(f"Error: {e}")
        elif op == "3":
            break
        else:
            print("Opción inválida.")

conversor_bases()