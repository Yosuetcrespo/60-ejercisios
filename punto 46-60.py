import re

def validar_email():
    email = input("Correo electrónico: ").strip()

    if " " in email:
        print(" No puede contener espacios.")
        return
    if email.count("@") != 1:
        print(" Debe tener exactamente un '@'.")
        return

    patron = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4}$"
    if re.match(patron, email):
        usuario, dominio = email.split("@")
        print(f" Correo válido")
        print(f"   Usuario: {usuario}")
        print(f"   Dominio: {dominio}")
    else:
        print(" Formato inválido (usuario@dominio.ext).")

validar_email()