def convertidor_monedas():
    tasas = {
        "USD": 0.00025, 
        "EUR": 0.00023,
        "JPY": 0.038,
    }
    simbolos = {"USD": "$", "EUR": "€", "JPY": "¥"}
    
    try:
        cop = float(input("Cantidad en COP: $"))
        if cop < 0:
            print("Valor inválido.")
            return
    except ValueError:
        print("Valor inválido.")
        return
    
    print("\nMoneda destino:")
    print("1. USD (Dólar)")
    print("2. EUR (Euro)")
    print("3. JPY (Yen)")
    print("4. Todas")
    opcion = input("Opción: ")
    
    if opcion == "1":
        print(f"${cop:,.2f} COP = {simbolos['USD']}{cop*tasas['USD']:,.2f} USD")
    elif opcion == "2":
        print(f"${cop:,.2f} COP = {simbolos['EUR']}{cop*tasas['EUR']:,.2f} EUR")
    elif opcion == "3":
        print(f"${cop:,.2f} COP = {simbolos['JPY']}{cop*tasas['JPY']:,.2f} JPY")
    elif opcion == "4":
        for moneda, tasa in tasas.items():
            print(f"${cop:,.2f} COP = {simbolos[moneda]}{cop*tasa:,.2f} {moneda}")
    else:
        print("Opción inválida.")

convertidor_monedas()