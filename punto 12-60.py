def es_primo(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def primos_en_rango():
    try:
        inicio = int(input("Número inicial: "))
        fin = int(input("Número final: "))
    except ValueError:
        print("Valores inválidos.")
        return
    
    if inicio < 0 or fin < 0:
        print("Deben ser enteros positivos.")
        return
    if inicio > fin:
        inicio, fin = fin, inicio
    
    primos = [n for n in range(inicio, fin + 1) if es_primo(n)]
    print(f"\nPrimos en [{inicio}, {fin}]: {primos}")
    print(f"Cantidad total: {len(primos)}")

primos_en_rango()