def busqueda_binaria(lista, objetivo):
    izq, der = 0, len(lista) - 1
    comparaciones = 0
    while izq <= der:
        comparaciones += 1
        medio = (izq + der) // 2
        if lista[medio] == objetivo:
            return medio, comparaciones
        elif lista[medio] < objetivo:
            izq = medio + 1
        else:
            der = medio - 1
    return -1, comparaciones

def main_busqueda():
    lista = sorted([105, 203, 310, 415, 502, 618, 725, 830,
                    941, 1050, 1160, 1275, 1380, 1490, 1510,
                    1620, 1735, 1840, 1950, 2060])
    print(f"Catálogo ordenado ({len(lista)} libros):")
    print(lista)
    try:
        objetivo = int(input("\nCódigo ISBN a buscar: "))
    except ValueError:
        print("Código inválido.")
        return
    pos, comps = busqueda_binaria(lista, objetivo)
    if pos != -1:
        print(f" Encontrado en posición {pos} (tras {comps} comparaciones).")
    else:
        print(f" No encontrado (tras {comps} comparaciones).")

main_busqueda()