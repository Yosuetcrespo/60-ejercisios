def cajero_con_inventario():
    inv = {100000: 5, 50000: 10, 20000: 20, 10000: 30}

    def total_disponible():
        return sum(d * c for d, c in inv.items())

    print(f"Efectivo disponible: ${total_disponible():,}")
    try:
        monto = int(input("Monto a retirar: $"))
    except ValueError:
        print("Monto inválido.")
        return

    if monto <= 0 or monto % 10000 != 0:
        print("Debe ser múltiplo de $10.000.")
        return
    if monto > total_disponible():
        print("El cajero no tiene suficiente efectivo.")
        return

    temp = dict(inv)
    restante = monto
    entrega = {}
    for d in sorted(inv, reverse=True):
        usar = min(restante // d, temp[d])
        if usar:
            entrega[d] = usar
            temp[d] -= usar
            restante -= usar * d

    if restante != 0:
        print("No hay combinación exacta con el inventario actual.")
        return

    print(f"\n ENTREGA: ${monto:,} ")
    for d in sorted(entrega, reverse=True):
        print(f"  ${d:,}: {entrega[d]} billete(s)")
    inv.update(temp)
    print(f"\nInventario actualizado:")
    for d in sorted(inv, reverse=True):
        print(f"  ${d:,}: {inv[d]}")

cajero_con_inventario()