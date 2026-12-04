def cifrar_cesar(texto, desplazamiento):
    resultado = ""
    for c in texto:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            resultado += chr((ord(c) - base + desplazamiento) % 26 + base)
        else:
            resultado += c
    return resultado

def descifrar_cesar(texto, desplazamiento):
    return cifrar_cesar(texto, -desplazamiento)

def main_cesar():
    print("1. Cifrar  2. Descifrar")
    opcion = input("Opción: ")
    texto = input("Mensaje: ")
    try:
        clave = int(input("Desplazamiento (1-25): "))
    except ValueError:
        print("Clave inválida.")
        return
    if not 1 <= clave <= 25:
        print("La clave debe estar entre 1 y 25.")
        return
    
    if opcion == "1":
        print(f"Texto cifrado: {cifrar_cesar(texto, clave)}")
    elif opcion == "2":
        print(f"Texto descifrado: {descifrar_cesar(texto, clave)}")
    else:
        print("Opción inválida.")

main_cesar()