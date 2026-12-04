import string

def validar_contrasena():
    pwd = input("Ingrese una contraseña: ")
    fallos = []

    if len(pwd) < 8:
        fallos.append("Mínimo 8 caracteres")
    if not any(c.isupper() for c in pwd):
        fallos.append("Al menos una mayúscula")
    if not any(c.islower() for c in pwd):
        fallos.append("Al menos una minúscula")
    if not any(c.isdigit() for c in pwd):
        fallos.append("Al menos un dígito")
    if not any(c in string.punctuation for c in pwd):
        fallos.append("Al menos un carácter especial")

    criterios_ok = 5 - len(fallos)
    if criterios_ok == 5:
        fortaleza = "FUERTE"
    elif criterios_ok >= 3:
        fortaleza = "MEDIA"
    else:
        fortaleza = "DÉBIL"

    print(f"\nFortaleza: {fortaleza}")
    if fallos:
        print("Políticas incumplidas:")
        for f in fallos:
            print(f" {f}")
    else:
        print(" Contraseña válida.")

validar_contrasena()