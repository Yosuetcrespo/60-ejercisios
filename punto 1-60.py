
print("SISTEMA DE FACTURACIÓN")

monto=float(input("Ingrese el monto de la compra: $"))
cliente=input("Tipo de cliente (Regular, VIP o Corporativo): ").lower()
articulos=int(input("Cantidad de artículos: "))

if monto < 0 or articulos < 0:
    print("Error: los valores no pueden ser negativos.")

else:
    descuento = 0

    if cliente == "vip":
        if monto > 500000:
            descuento = monto * 0.15

    elif cliente == "corporativo":
        descuento = monto * 0.10

        if articulos > 20:
            descuento = descuento + (monto * 0.05)

    elif cliente == "regular":
        if monto > 300000:
            descuento = monto * 0.05

    else:
        print("Tipo de cliente no válido.")

    if cliente in ["vip", "corporativo", "regular"]:

        subtotal = monto - descuento
        iva = subtotal * 0.19
        total = subtotal + iva

        print("\nFACTURA ")
        print("Subtotal: $", monto)
        print("Descuento: $", descuento)
        print("IVA (19%): $", iva)
        print("TOTAL A PAGAR: $", total)
