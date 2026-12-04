def calculadora_propina():
    try:
        consumo = float(input("Consumo total: $"))
        propina_pct = float(input("Porcentaje de propina (ej. 10): "))
        personas = int(input("Cantidad de personas: "))
    except ValueError:
        print("Datos inválidos.")
        return
    
    if consumo < 0 or propina_pct < 0:
        print("Valores negativos no permitidos.")
        return
    if personas <= 0:
        print(" Error: no se puede dividir entre cero personas.")
        return
    
    valor_propina = consumo * (propina_pct / 100)
    total = consumo + valor_propina
    cuota_individual = round(total / personas, 2)
    
    print("\n RESUMEN DE CUENTA ")
    print(f"Consumo:           ${consumo:,.2f}")
    print(f"Propina ({propina_pct:.0f}%):    ${valor_propina:,.2f}")
    print(f"Total a pagar:     ${total:,.2f}")
    print(f"Cuota por persona: ${cuota_individual:,.2f} ({personas} personas)")

calculadora_propina()