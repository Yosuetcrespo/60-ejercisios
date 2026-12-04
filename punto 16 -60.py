def sistema_turnos():
    cola = []
    contador = 0
    
    while True:
        print(f"\nTURNOS (En espera: {len(cola)})")
        print("1. Tomar turno")
        print("2. Atender turno")
        print("3. Ver cola")
        print("4. Salir")
        opcion = input("Opción: ")
        
        if opcion == "1":
            contador += 1
            turno = f"T-{contador:03d}"
            cola.append(turno)
            print(f"Turno asignado: {turno}")
        
        elif opcion == "2":
            if cola:
                turno = cola.pop(0)
                print(f"Atendiendo turno: {turno}")
            else:
                print("No hay turnos en espera.")
        
        elif opcion == "3":
            if cola:
                print("Cola de espera:")
                for i, t in enumerate(cola, 1):
                    print(f"  {i}. {t}")
            else:
                print("Cola vacía.")
        
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")

sistema_turnos()