def analisis_ventas():
    sucursales = ["Norte", "Sur", "Centro", "Occidente"]
    meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
    ventas = [
        [120, 135, 110, 145, 160, 150],
        [100,  95, 105, 120, 115, 130],
        [150, 160, 170, 165, 180, 175],
        [ 80,  90,  85, 100,  95, 110],
    ]

    print(f"{'Sucursal':12s}", end="")
    for m in meses:
        print(f"{m:>7s}", end="")
    print(f"{'TOTAL':>10s}")
    print("-" * (12 + 7*6 + 10))

    totales_fila = []
    for i, suc in enumerate(sucursales):
        print(f"{suc:12s}", end="")
        for v in ventas[i]:
            print(f"{v:>7d}", end="")
        tf = sum(ventas[i])
        totales_fila.append(tf)
        print(f"{tf:>10d}")

    print("-" * (12 + 7*6 + 10))
    totales_col = [sum(ventas[i][j] for i in range(4)) for j in range(6)]
    print(f"{'TOTAL':12s}", end="")
    for tc in totales_col:
        print(f"{tc:>7d}", end="")
    print(f"{sum(totales_fila):>10d}")

    idx_max = totales_fila.index(max(totales_fila))
    idx_min_mes = totales_col.index(min(totales_col))
    print(f"\nS Sucursal con mayores ventas: {sucursales[idx_max]} ({max(totales_fila)})")
    print(f" Mes con menores ventas globales: {meses[idx_min_mes]} ({min(totales_col)})")

analisis_ventas()