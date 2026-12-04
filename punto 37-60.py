import random

def bubble_sort_traza(lista):
    n = len(lista)
    intercambios_totales = 0
    for i in range(n - 1):
        intercambio = False
        for j in range(n - 1 - i):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                intercambios_totales += 1
                intercambio = True
        print(f"Pasada {i+1}: {lista}")
        if not intercambio:
            print("  (Sin intercambios → lista ordenada, se detiene)")
            break
    return intercambios_totales

def main_bubble():
    lista = [random.randint(1, 100) for _ in range(10)]
    print(f"Lista original: {lista}\n")
    total = bubble_sort_traza(lista)
    print(f"\nLista ordenada: {lista}")
    print(f"Total de intercambios: {total}")

main_bubble()