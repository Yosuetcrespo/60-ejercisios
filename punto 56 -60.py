import json
import os

def sistema_inventario_json():
    archivo = "inventario.json"
    inventario = {}
    if os.path.exists(archivo):
        with open(archivo, "r", encoding="utf-8") as f:
            inventario = json.load(f)
        print(f" Inventario cargado ({len(inventario)} productos).")

    while True:
        print("\n1.Agregar  2.Vender  3.Ver  4.Guardar  5.Salir")
        op = input("Opción: ")

        if op == "1":
            cod = input("Código: ").strip().upper()
            nombre = input("Nombre: ").strip()
            try:
                precio = float(input("Precio: $"))
                stock = int(input("Stock: "))
            except ValueError:
                print("Datos inválidos.")
                continue
            if cod in inventario:
                print("Código ya existe.")
                continue
            inventario[cod] = {"nombre": nombre, "precio": precio, "stock": stock}
            print(" Producto agregado.")

        elif op == "2":
            cod = input("Código a vender: ").strip().upper()
            if cod not in inventario:
                print("No existe.")
                continue
            try:
                cant = int(input("Cantidad: "))
            except ValueError:
                print("Cantidad inválida.")
                continue
            if cant <= 0 or cant > inventario[cod]["stock"]:
                print("Stock insuficiente.")
                continue
            inventario[cod]["stock"] -= cant
            total = cant * inventario[cod]["precio"]
            print(f" Venta realizada: ${total:,.2f}")

        elif op == "3":
            if not inventario:
                print("Inventario vacío.")
            else:
                for cod, d in inventario.items():
                    print(f"  {cod} | {d['nombre']} | ${d['precio']:,.2f} | stock: {d['stock']}")

        elif op == "4":
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump(inventario, f, indent=2, ensure_ascii=False)
            print(" Guardado.")

        elif op == "5":
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump(inventario, f, indent=2, ensure_ascii=False)
            print(" Guardado automático. Saliendo...")
            break
        else:
            print("Opción inválida.")

sistema_inventario_json()