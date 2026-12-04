def analizar_texto():
    texto = input("Ingrese un párrafo de texto:\n")
    
    for signo in ".,;:!?¿¡\"'()[]{}":
        texto = texto.replace(signo, "")
    
    texto = texto.lower()
    palabras = texto.split()
    
    total_palabras = len(palabras)
    unicas = set(palabras)
    num_unicas = len(unicas)
    
    frecuencias = {}
    for p in palabras:
        frecuencias[p] = frecuencias.get(p, 0) + 1
    
    palabra_mas_frecuente = max(frecuencias, key=frecuencias.get)
    
    print("\nANÁLISIS LINGÜÍSTICO")
    print(f"Total de palabras: {total_palabras}")
    print(f"Palabras únicas: {num_unicas}")
    print(f"Riqueza léxica: {(num_unicas/total_palabras)*100:.1f}%")
    print(f"Palabra más frecuente: '{palabra_mas_frecuente}' "
          f"({frecuencias[palabra_mas_frecuente]} apariciones)")
    
    print("\nTop 10 palabras por frecuencia:")
    top = sorted(frecuencias.items(), key=lambda x: -x[1])[:10]
    for palabra, freq in top:
        print(f"  {palabra}: {freq}")

analizar_texto()