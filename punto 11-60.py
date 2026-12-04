def evaluador_calificaciones():
    
    def pedir_nota(msg):
        while True:
            try:
                n = float(input(msg))
                if 0 <= n <= 5:
                    return n
                print("Nota entre 0 y 5.")
            except ValueError:
                print("Valor inválido.")
    
    print("CORTE 1 (30%)")
    c1_parcial = pedir_nota("  Parcial Corte 1: ")
    c1_taller = pedir_nota("  Taller Corte 1: ")
    corte1 = c1_parcial * 0.6 + c1_taller * 0.4
    
    print("CORTE 2 (30%)")
    c2_parcial = pedir_nota("  Parcial Corte 2: ")
    c2_taller = pedir_nota("  Taller Corte 2: ")
    corte2 = c2_parcial * 0.6 + c2_taller * 0.4
    
    print("CORTE 3 (40%)")
    c3_parcial = pedir_nota("  Parcial Corte 3: ")
    c3_taller = pedir_nota("  Taller Corte 3: ")
    corte3 = c3_parcial * 0.6 + c3_taller * 0.4
    
    nota_final = corte1 * 0.3 + corte2 * 0.3 + corte3 * 0.4
    
    if nota_final >= 3.0:
        estado = "APRUEBA"
    elif nota_final >= 2.0:
        estado = "HABILITA"
    else:
        estado = "REPRUEBA"
    
    print(f"\nNota Corte 1: {corte1:.2f}")
    print(f"Nota Corte 2: {corte2:.2f}")
    print(f"Nota Corte 3: {corte3:.2f}")
    print(f"NOTA FINAL:   {nota_final:.2f} → {estado}")
    
    acumulado = corte1 * 0.3 + corte2 * 0.3
    necesario = (3.0 - acumulado) / 0.4
    print(f"\nPara aprobar (>=3.0), necesita en Corte 3: {necesario:.2f}")
    if necesario > 5.0:
        print("  (Imposible: supera la nota máxima de 5.0)")
    elif necesario < 0:
        print("  (Ya tiene asegurada la aprobación)")

evaluador_calificaciones()