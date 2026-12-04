def mochila(items, capacidad):
    n = len(items)
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        peso, valor = items[i-1][1], items[i-1][2]
        for w in range(capacidad + 1):
            if peso > w:
                dp[i][w] = dp[i-1][w]
            else:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-peso] + valor)
    seleccion = []
    w = capacidad
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            seleccion.append(items[i-1])
            w -= items[i-1][1]

    return dp[n][capacidad], seleccion

def main_mochila():
    items = [
        ("Linterna",  2, 10),
        ("Saco",      5, 25),
        ("Comida",    3, 15),
        ("Agua",      4, 20),
        ("Botiquín",  1,  8),
        ("Mapa",      1,  5),
    ]
    cap = int(input("Capacidad de la mochila (kg): "))
    valor, sel = mochila(items, cap)
    print(f"\nValor máximo: {valor}")
    print("Artículos seleccionados:")
    peso_total = 0
    for nom, p, v in sel:
        print(f"  {nom} (peso {p}, valor {v})")
        peso_total += p
    print(f"Peso total: {peso_total} kg / {cap} kg")

main_mochila()