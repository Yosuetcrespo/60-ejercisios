def validar_luhn():
    numero = input("Ingrese el número de tarjeta (16 dígitos): ")
    numero = numero.replace(" ", "").replace("-", "")
    
    if not numero.isdigit():
        print("Error: la tarjeta debe contener solo dígitos.")
        return
    if len(numero) != 16:
        print("Error: el número debe tener exactamente 16 dígitos.")
        return
    
    digitos = [int(d) for d in numero]
    suma = 0
    
    for i in range(len(digitos) - 2, -1, -2):
        doble = digitos[i] * 2
        if doble > 9:
            doble -= 9
        digitos[i] = doble
    
    suma = sum(digitos)
    
    if suma % 10 == 0:
        print(f" Tarjeta VÁLIDA (suma Luhn = {suma})")
    else:
        print(f" Tarjeta INVÁLIDA (suma Luhn = {suma}, no múltiplo de 10)")

validar_luhn()