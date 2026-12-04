def gestionar_inventario():
    inventario = {
        "P001": {"nombre": "Arroz", "existencia": 50, "minimo_requerido": 20, "costo_unitario": 2500},
        "P002": {"nombre": "Aceite", "existencia": 10, "minimo_requerido": 15, "costo_unitario": 8000},
        "P003": {"nombre": "Leche", "existencia": 5, "minimo_requerido": 30, "costo_unitario": 3500},
        "P004": {"nombre": "Panela", "existencia": 40, "minimo_requerido": 10, "costo_unitario": 2000},
    }
    
    while True:
        print("\nGESTIÓN DE INVENTARIO")
        print("1. Registrar venta")
        print("2. Generar reporte de reabastecimiento")
        print("3. Ver inventario completo")
        print("4. Salir")
        opcion = input("Opción: ")
        
        if opcion == "1":
            codigo = input("Código del producto: ").upper()
            if codigo not in inventario:
                print("Producto no encontrado.")
                continue
            try:
                cantidad = int(input("Unidades a vender: "))
                if cantidad <= 0:
                    print("Cantidad inválida.")
                    continue
                if cantidad > inventario[codigo]["existencia"]:
                    print("No hay suficiente existencia.")
                    continue
                inventario[codigo]["existencia"] -= cantidad
                print(f"Venta registrada. Nueva existencia: {inventario[codigo]['existencia']}")
            except ValueError:
                print("Cantidad inválida.")
        
        elif opcion == "2":
            print("\nREPORTE DE REABASTECIMIENTO ")
            total_costo = 0
            for cod, datos in inventario.items():
                if datos["existencia"] < datos["minimo_requerido"]:
                    faltante = datos["minimo_requerido"] - datos["existencia"]
                    costo = faltante * datos["costo_unitario"]
                    total_costo += costo
                    print(f"{cod} - {datos['nombre']}: existencia={datos['existencia']}, "
                          f"mínimo={datos['minimo_requerido']}, faltan={faltante}, "
                          f"costo=${costo:,}")
            print(f"\nValor total estimado de reabastecimiento: ${total_costo:,}")
        
        elif opcion == "3":
            print("\nINVENTARIO COMPLETO")
            for cod, datos in inventario.items():
                print(f"{cod} - {datos['nombre']}: {datos['existencia']} unidades "
                      f"(mínimo: {datos['minimo_requerido']})")
        
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")

gestionar_inventario()