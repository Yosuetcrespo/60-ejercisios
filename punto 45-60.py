def cine_reservas():
    FILAS, COLS = 5, 8
    sala = [[0]*COLS for _ in range(FILAS)]

    def mostrar():
        print("\n   " + "".join(f"{c+1:>3}" for c in range(COLS)))
        for i in range(FILAS):
            print(f"{chr(65+i)}  ", end="")
            for j in range(COLS):
                print("[X]" if sala[i][j] else "[ ]", end="")
            print()
        ocupados = sum(sum(f) for f in sala)
        print(f"Ocupación: {ocupados}/{FILAS*COLS} ({ocupados/(FILAS*COLS)*100:.1f}%)")

    while True:
        print("\n1. Ver sala  2. Reservar  3. Liberar  4. Salir")
        op = input("Opción: ")
        if op == "1":
            mostrar()
        elif op == "2":
            coord = input("Asiento (ej. A3): ").strip().upper()
            if len(coord) < 2 or not coord[0].isalpha() or not coord[1:].isdigit():
                print("Formato inválido.")
                continue
            f = ord(coord[0]) - ord('A')
            c = int(coord[1:]) - 1
            if not (0 <= f < FILAS and 0 <= c < COLS):
                print("Asiento fuera de rango.")
                continue
            if sala[f][c]:
                print("Asiento ya ocupado.")
            else:
                sala[f][c] = 1
                print(f"Asiento {coord} reservado.")
        elif op == "3":
            coord = input("Asiento a liberar: ").strip().upper()
            try:
                f = ord(coord[0]) - ord('A')
                c = int(coord[1:]) - 1
                if 0 <= f < FILAS and 0 <= c < COLS and sala[f][c]:
                    sala[f][c] = 0
                    print(f"Asiento {coord} liberado.")
                else:
                    print("Asiento no estaba ocupado o inválido.")
            except (ValueError, IndexError):
                print("Formato inválido.")
        elif op == "4":
            break
        else:
            print("Opción inválida.")

cine_reservas()