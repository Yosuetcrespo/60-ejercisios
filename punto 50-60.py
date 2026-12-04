import heapq
import itertools

def gestor_tareas():
    cola = []
    contador = itertools.count()

    while True:
        print("\n1. Agregar  2. Atender  3. Ver cola  4. Salir")
        op = input("Opción: ")

        if op == "1":
            desc = input("Descripción: ").strip()
            try:
                prio = int(input("Prioridad (1=alta, 2=media, 3=baja): "))
                if prio not in (1, 2, 3):
                    print("Prioridad inválida.")
                    continue
            except ValueError:
                print("Prioridad inválida.")
                continue
            heapq.heappush(cola, (prio, next(contador), desc))
            print(f" Tarea agregada: [{prio}] {desc}")

        elif op == "2":
            if cola:
                prio, _, desc = heapq.heappop(cola)
                print(f" Atendiendo: [{prio}] {desc}")
            else:
                print("No hay tareas pendientes.")

        elif op == "3":
            if not cola:
                print("Cola vacía.")
            else:
                print("Tareas pendientes (orden de atención):")
                for prio, _, desc in sorted(cola):
                    etiqueta = {1: "ALTA", 2: "MEDIA", 3: "BAJA"}[prio]
                    print(f"  [{etiqueta}] {desc}")

        elif op == "4":
            break
        else:
            print("Opción inválida.")

gestor_tareas()