def agenda_contactos():
    agenda = {}
    while True:
        print("\n AGENDA")
        print("1. Agregar  2. Buscar  3. Eliminar  4. Listar  5. Salir")
        op = input("Opción: ")

        if op == "1":
            nombre = input("Nombre: ").strip().title()
            tel = input("Teléfono (7-10 dígitos): ").strip()
            if not tel.isdigit() or not (7 <= len(tel) <= 10):
                print("Teléfono inválido.")
                continue
            if nombre in agenda:
                print(f"⚠️ {nombre} ya existe (tel: {agenda[nombre]}).")
                continue
            agenda[nombre] = tel
            print(f"{nombre} agregado.")

        elif op == "2":
            q = input("Buscar: ").strip().lower()
            encontrados = {k: v for k, v in agenda.items() if q in k.lower()}
            if encontrados:
                print("Resultados:")
                for k, v in encontrados.items():
                    print(f"  {k}: {v}")
            else:
                print("Sin coincidencias.")

        elif op == "3":
            nombre = input("Nombre a eliminar: ").strip().title()
            if nombre in agenda:
                del agenda[nombre]
                print(f"{nombre} eliminado.")
            else:
                print("No encontrado.")

        elif op == "4":
            if not agenda:
                print("Agenda vacía.")
            else:
                print("Contactos:")
                for k in sorted(agenda):
                    print(f"  {k}: {agenda[k]}")

        elif op == "5":
            break
        else:
            print("Opción inválida.")

agenda_contactos()