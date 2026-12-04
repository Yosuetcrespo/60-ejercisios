def simulador_inversion():
    try:
        capital = float(input("Capital inicial: $"))
        tasa = float(input("Tasa anual (%): ")) / 100
        anios = int(input("Años: "))
        n = int(input("Capitalizaciones por año (1=mensual, 12=mensual, etc.): "))
    except ValueError:
        print("Datos inválidos.")
        return

    if capital <= 0 or tasa < 0 or anios <= 0 or n <= 0:
        print("Valores inválidos.")
        return

    print(f"\n{'Año':>4} {'Interés Compuesto':>20} {'Interés Simple':>18}")
    print("-" * 45)

    for t in range(1, anios + 1):
        monto_comp = capital * (1 + tasa / n) ** (n * t)
        monto_simp = capital * (1 + tasa * t)
        print(f"{t:>4} {monto_comp:>20,.2f} {monto_simp:>18,.2f}")

    monto_final = capital * (1 + tasa / n) ** (n * anios)
    monto_simple = capital * (1 + tasa * anios)
    diferencia = monto_final - monto_simple

    print(f"\nMonto final (compuesto): ${monto_final:,.2f}")
    print(f"Monto final (simple):    ${monto_simple:,.2f}")
    print(f"Ganancia extra por capitalización: ${diferencia:,.2f}")

simulador_inversion()