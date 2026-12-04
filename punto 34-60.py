import random

def juego_adivinanza():
    objetivo = random.randint(1, 100)
    intentos = 0
    max_intentos = 7

    print("Adivina el número entre 1 y 100 (máx. 7 intentos):")
    while intentos < max_intentos:
        try:
            guess = int(input(f"Intento {intentos+1}: "))
        except ValueError:
            print("Ingresa un número válido.")
            continue
        intentos += 1

        if guess == objetivo:
            print(f"🎉 ¡Correcto! Lo lograste en {intentos} intentos.")
            return
        elif guess < objetivo:
            print("  El número es MAYOR.")
        else:
            print("  El número es MENOR.")

    print(f" Agotaste los intentos. El número era {objetivo}.")

juego_adivinanza()