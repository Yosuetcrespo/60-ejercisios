import random

def selection_sort(lista):
    n = len(lista)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if lista[j] < lista[min_idx]:
                min_idx = j
        if min_idx != i:
            lista[i], lista[min_idx] = lista[min_idx], lista[i]
            print(f"Paso {i+1}: intercambio pos {i}<->{min_idx} → {lista}")

def main_selection():
    lista = [random.randint(1, 100) for _ in range(20)]
    print(f"Lista original:\n{lista}\n")
    selection_sort(lista)
    print(f"\nLista ordenada:\n{lista}")

main_selection()