def comprimir_rle(texto):
    if not texto:
        return ""
    resultado = []
    actual = texto[0]
    contador = 1
    for c in texto[1:]:
        if c == actual:
            contador += 1
        else:
            resultado.append(f"{actual}{contador}")
            actual = c
            contador = 1
    resultado.append(f"{actual}{contador}")
    return "".join(resultado)

def descomprimir_rle(texto):
    resultado = []
    i = 0
    while i < len(texto):
        caracter = texto[i]
        i += 1
        num = ""
        while i < len(texto) and texto[i].isdigit():
            num += texto[i]
            i += 1
        resultado.append(caracter * int(num))
    return "".join(resultado)

def main_rle():
    original = input("Cadena a comprimir: ")
    comprimida = comprimir_rle(original)
    descomprimida = descomprimir_rle(comprimida)
    
    print(f"Original:      {original} ({len(original)} chars)")
    print(f"Comprimida:    {comprimida} ({len(comprimida)} chars)")
    print(f"Descomprimida: {descomprimida}")
    if len(original) > 0:
        print(f"Compresión lograda: {(1 - len(comprimida)/len(original))*100:.1f}%")
    print(f"Verificación: {'OK' if descomprimida == original else 'ERROR'}")

main_rle()