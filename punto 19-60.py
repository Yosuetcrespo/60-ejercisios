import random
import string

def generar_contrasena(longitud=12):
    if longitud < 8:
        print("Longitud mínima recomendada: 8")
        longitud = 8
    
    mayusculas = string.ascii_uppercase
    minusculas = string.ascii_lowercase
    digitos = string.digits
    especiales = "!@#$%^&*()-_=+"
    
    contrasena = [
        random.choice(mayusculas),
        random.choice(minusculas),
        random.choice(digitos),
        random.choice(especiales),
    ]
    
    todos = mayusculas + minusculas + digitos + especiales
    contrasena += [random.choice(todos) for _ in range(longitud - 4)]
    random.shuffle(contrasena)
    return "".join(contrasena)

def main_password():
    try:
        longitud = int(input("Longitud de la contraseña (>=8): "))
    except ValueError:
        longitud = 12
    print(f"Contraseña generada: {generar_contrasena(longitud)}")

main_password()