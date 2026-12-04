def tabla_amortizacion():
    try:
        monto = float(input("Monto del préstamo: $"))
        tasa_mensual = float(input("Tasa de interés mensual (%): ")) / 100
        plazo = int(input("Plazo en meses: "))
    except ValueError:
        print("Datos inválidos.")
        return
    
    if monto <= 0 or plazo <= 0 or tasa_mensual < 0:
        print("Valores inválidos.")
        return
    
    if tasa_mensual == 0:
        cuota = monto / plazo
    else:
        cuota = monto * (tasa_mensual * (1 + tasa_mensual) ** plazo) / \
                ((1 + tasa_mensual) ** plazo - 1)
    
    print(f"\nCuota mensual fija: ${cuota:,.2f}")
    print(f"\n{'Per':>4} {'Saldo Inicial':>15} {'Cuota':>12} {'Interés':>12} "
          f"{'Abono Capital':>14} {'Saldo Final':>15}")
    print("-" * 75)
    
    saldo = monto
    for periodo in range(1, plazo + 1):
        interes = saldo * tasa_mensual
        if periodo == plazo:
            abono = saldo
            cuota_p = saldo + interes
        else:
            abono = cuota - interes
            cuota_p = cuota
        saldo_final = saldo - abono
        
        print(f"{periodo:>4} {saldo:>15,.2f} {cuota_p:>12,.2f} {interes:>12,.2f} "
              f"{abono:>14,.2f} {saldo_final:>15,.2f}")
        saldo = saldo_final
    
    print(f"\nSaldo final tras {plazo} meses: ${saldo:,.2f}")

tabla_amortizacion()