
peso = float(input("Ingrese su peso en kilogramos: "))
estatura = float(input("Ingrese su estatura en metros: "))

if peso <= 0 or estatura <= 0 or estatura > 3:
    print("Error: ingrese valores positivos y la estatura en metros.")
else:
    imc = peso / (estatura ** 2)

    print("Su IMC es:", round(imc, 2))

    if imc < 18.5:
        print("Clasificacion: Bajo peso")
    elif imc < 25:
        print("Clasificacion: Normal")
    elif imc < 30:
        print("Clasificacion: Sobrepeso")
    else:
        print("Clasificacion: Obesidad")
