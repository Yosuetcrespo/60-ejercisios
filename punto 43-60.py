def analizar_texto():
    texto = input("Ingrese un texto:\n")
    acentos = str.maketrans("áéíóúÁÉÍÓÚüÜ", "aeiouAEIOUuU")
    texto = texto.translate(acentos).lower()

    vocales = set("aeiou")
    freq = {}
    v = c = d = esp = espc = 0

    for ch in texto:
        if ch.isalpha():
            freq[ch] = freq.get(ch, 0) + 1
            if ch in vocales:
                v += 1
            else:
                c += 1
        elif ch.isdigit():
            d += 1
        elif ch.isspace():
            esp += 1
        else:
            espc += 1

    print(f"\nVocales:     {v}")
    print(f"Consonantes: {c}")
    print(f"Dígitos:     {d}")
    print(f"Espacios:    {esp}")
    print(f"Especiales:  {espc}")

    print("\nFrecuencia por letra:")
    for k in sorted(freq):
        print(f"  {k}: {freq[k]}")

    if freq:
        max_letra = max(freq, key=freq.get)
        print(f"\nLetra más frecuente: '{max_letra}' ({freq[max_letra]} veces)")

analizar_texto()