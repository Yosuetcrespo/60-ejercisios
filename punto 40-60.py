import time

def fact_rec(n):
    return 1 if n <= 1 else n * fact_rec(n - 1)

def fact_iter(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r

def fib_rec(n):
    return n if n < 2 else fib_rec(n - 1) + fib_rec(n - 2)

def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def pot_rec(base, exp):
    if exp == 0:
        return 1
    return base * pot_rec(base, exp - 1)

def comparar():
    n = int(input("Valor de n (para factorial y fibonacci): "))
    print(f"\nFactorial recursivo({n}) = {fact_rec(n)}")
    print(f"Factorial iterativo({n}) = {fact_iter(n)}")

    t0 = time.time(); fr = fib_rec(n); t1 = time.time()
    fi = fib_iter(n); t2 = time.time()
    print(f"\nFibonacci recursivo({n}) = {fr} (tiempo: {t1-t0:.6f}s)")
    print(f"Fibonacci iterativo({n}) = {fi} (tiempo: {t2-t1:.6f}s)")

    base = int(input("\nBase para potencia: "))
    exp = int(input("Exponente: "))
    print(f"{base}^{exp} = {pot_rec(base, exp)} (recursivo)")

comparar()