def cifrar_xor(texto, clave):
    if not clave:
        raise ValueError("La clave no puede estar vacía.")
    return "".join(
        chr(ord(c) ^ ord(clave[i % len(clave)]))
        for i, c in enumerate(texto)
    )

def main_xor():
    texto = input("Mensaje: ")
    clave = input("Clave: ")

    cifrado = cifrar_xor(texto, clave)
    hex_repr = cifrado.encode("utf-8").hex()

    descifrado = cifrar_xor(cifrado, clave)

    print(f"\nOriginal:    {texto}")
    print(f"Cifrado(hex): {hex_repr}")
    print(f"Descifrado:   {descifrado}")
    print(f"Verificación: {' OK' if descifrado == texto else ' ERROR'}")

main_xor()