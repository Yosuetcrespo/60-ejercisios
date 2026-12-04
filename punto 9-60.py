def cajero_automatico():
    saldo_disponible = 2000000
    billetes = [100000, 50000, 20000, 10000]
    
    print(f"Saldo disponible: ${saldo_disponible:,}")
    try:
        monto = int(input("Monto a retirar: $"))
    except ValueError:
        print("Monto inválido.")
        return
    
    if monto <= 0:
        print("El monto debe ser positivo.")
        return
    if monto > saldo_disponible:
        print("Fondos insuficientes.")
        return
    if monto % 10000 != 0:
        print("El monto debe ser múltiplo de $10.000.")
        return
    
    print(f"\n DESGLOSE DE RETIRO: ${monto:,} ")
    restante = monto
    total_billetes = 0
    for denominacion in billetes:
        cantidad = restante // denominacion
        if cantidad > 0:
            print(f"  ${denominacion:,}: {cantidad} billete(s)")
            total_billetes += cantidad
            restante %= denominacion
    print(f"\nTotal de billetes entregados: {total_billetes}")
    print(f"Nuevo saldo: ${saldo_disponible - monto:,}")

cajero_automatico()
