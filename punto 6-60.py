def conversor_temperatura():
    try:
        celsius = float(input("Ingrese la temperatura en °C: "))
        
        if celsius < -273.15:
            print("Advertencia: temperatura inferior al cero absoluto (-273.15 °C).")
        
        fahrenheit = (celsius * 9/5) + 32
        kelvin = celsius + 273.15
        
        print("\nCONVERSIÓN DE TEMPERATURA")
        print(f"Celsius:    {celsius:.2f} °C")
        print(f"Fahrenheit: {fahrenheit:.2f} °F")
        print(f"Kelvin:     {kelvin:.2f} K")
    except ValueError:
        print("Error: ingrese un valor numérico.")

conversor_temperatura()