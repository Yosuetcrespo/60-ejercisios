MORSE = {
    'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.',
    'H':'....','I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.',
    'O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-',
    'V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..',
    '0':'-----','1':'.----','2':'..---','3':'...--','4':'....-',
    '5':'.....','6':'-....','7':'--...','8':'---..','9':'----.',
}
INV = {v: k for k, v in MORSE.items()}

def texto_a_morse(texto):
    palabras = texto.upper().split()
    return " / ".join(" ".join(MORSE[c] for c in p if c in MORSE) for p in palabras)

def morse_a_texto(morse):
    palabras = morse.split(" / ")
    return " ".join("".join(INV[c] for c in p.split() if c in INV) for p in palabras)

def main_morse():
    print("1. Texto → Morse")
    print("2. Morse → Texto")
    op = input("Opción: ")
    if op == "1":
        t = input("Texto: ")
        m = texto_a_morse(t)
        print(f"Morse: {m}")
        print(f"Reversa: {morse_a_texto(m)}")
    elif op == "2":
        m = input("Morse (letras separadas por espacio, palabras por /): ")
        t = morse_a_texto(m)
        print(f"Texto: {t}")
    else:
        print("Opción inválida.")

main_morse()