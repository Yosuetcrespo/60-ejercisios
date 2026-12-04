def leer_matriz(filas, columnas, nombre):
    matriz = []
    print(f"Ingrese los elementos de la matriz {nombre} ({filas}x{columnas}):")
    for i in range(filas):
        fila = []
        for j in range(columnas):
            while True:
                try:
                    val = float(input(f"  [{i}][{j}]: "))
                    fila.append(val)
                    break
                except ValueError:
                    print("  Valor inválido.")
        matriz.append(fila)
    return matriz

def imprimir_matriz(m, nombre="Matriz"):
    print(f"\n{nombre}:")
    for fila in m:
        print("  " + "  ".join(f"{v:8.2f}" for v in fila))

def multiplicar_matrices():
    try:
        m = int(input("Filas de A (m): "))
        n = int(input("Columnas de A (n): "))
        p = int(input("Filas de B (p): "))
        q = int(input("Columnas de B (q): "))
    except ValueError:
        print("Datos inválidos.")
        return
    
    if n != p:
        print(f"No se puede multiplicar: columnas de A ({n}) ≠ filas de B ({p}).")
        return
    
    A = leer_matriz(m, n, "A")
    B = leer_matriz(p, q, "B")
    
    C = [[0] * q for _ in range(m)]
    for i in range(m):
        for j in range(q):
            for k in range(p):
                C[i][j] += A[i][k] * B[k][j]
    
    imprimir_matriz(A, "A")
    imprimir_matriz(B, "B")
    imprimir_matriz(C, "C = A × B")

multiplicar_matrices()