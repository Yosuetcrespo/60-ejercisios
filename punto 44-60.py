def buscar_subcadena(texto, sub):
    n, m = len(texto), len(sub)
    if m == 0 or m > n:
        return [], 0
    posiciones = []
    comparaciones = 0
    for i in range(n - m + 1):
        j = 0
        while j < m:
            comparaciones += 1
            if texto[i + j] != sub[j]:
                break
            j += 1
        if j == m:
            posiciones.append(i)
    return posiciones, comparaciones

def main_busqueda_sub():
    texto = input("Texto: ")
    sub = input("Subcadena a buscar: ")
    pos, comps = buscar_subcadena(texto, sub)
    if pos:
        print(f"Encontrada en posiciones: {pos}")
    else:
        print("No encontrada.")
    print(f"Comparaciones realizadas: {comps}")

main_busqueda_sub()