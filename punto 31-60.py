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

def fibonacci_primos():
    try:
        n = int(input("Cantidad de términos de Fibonacci: "))
        if n <= 0:
            print("Debe ser positivo.")
            return
    except ValueError:
        print("Valor inválido.")
        return

    fib = [1, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    fib = fib[:n]

    primos = [x for x in fib if es_primo(x)]

    print(f"\nSecuencia ({n} términos): {fib}")
    print(f"Términos primos: {primos}")
    print(f"Suma total: {sum(fib)}")
    print(f"Promedio: {sum(fib)/len(fib):.2f}")

fibonacci_primos()