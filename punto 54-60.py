from datetime import datetime

def simulacion_banco():
    cuentas = {}
    siguiente = [1001]

    def ahora():
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    while True:
        print("\n1.Crear  2.Depositar  3.Retirar  4.Transferir  5.Historial  6.Salir")
        op = input("Opción: ")

        if op == "1":
            titular = input("Titular: ").strip()
            tipo = input("Tipo (ahorro/corriente): ").strip().lower()
            if tipo not in ("ahorro", "corriente"):
                print("Tipo inválido.")
                continue
            num = siguiente[0]; siguiente[0] += 1
            cuentas[num] = {"titular": titular, "tipo": tipo,
                            "saldo": 0.0,
                            "historial": [(ahora(), "Apertura", 0.0)]}
            print(f" Cuenta {num} creada para {titular}.")

        elif op in ("2", "3"):
            try:
                num = int(input("Número de cuenta: "))
                monto = float(input("Monto: $"))
                if monto <= 0:
                    print("Monto inválido.")
                    continue
            except ValueError:
                print("Datos inválidos.")
                continue
            if num not in cuentas:
                print("Cuenta no existe.")
                continue
            if op == "2":
                cuentas[num]["saldo"] += monto
                cuentas[num]["historial"].append((ahora(), "Depósito", monto))
                print(f" Depósito. Nuevo saldo: ${cuentas[num]['saldo']:,.2f}")
            else:
                if cuentas[num]["saldo"] < monto:
                    print(" Saldo insuficiente.")
                    continue
                cuentas[num]["saldo"] -= monto
                cuentas[num]["historial"].append((ahora(), "Retiro", -monto))
                print(f" Retiro. Nuevo saldo: ${cuentas[num]['saldo']:,.2f}")

        elif op == "4":
            try:
                origen = int(input("Cuenta origen: "))
                destino = int(input("Cuenta destino: "))
                monto = float(input("Monto: $"))
            except ValueError:
                print("Datos inválidos.")
                continue
            if origen not in cuentas or destino not in cuentas:
                print("Cuenta(s) no existe(n).")
                continue
            if origen == destino:
                print("Origen y destino son iguales.")
                continue
            if cuentas[origen]["saldo"] < monto or monto <= 0:
                print(" Saldo insuficiente o monto inválido.")
                continue
            cuentas[origen]["saldo"] -= monto
            cuentas[destino]["saldo"] += monto
            cuentas[origen]["historial"].append((ahora(), f"Transferencia a {destino}", -monto))
            cuentas[destino]["historial"].append((ahora(), f"Transferencia de {origen}", monto))
            print(f" Transferencia realizada.")

        elif op == "5":
            try:
                num = int(input("Cuenta: "))
            except ValueError:
                print("Inválido.")
                continue
            if num not in cuentas:
                print("No existe.")
                continue
            c = cuentas[num]
            print(f"\nTitular: {c['titular']} | Tipo: {c['tipo']} | Saldo: ${c['saldo']:,.2f}")
            print("Historial:")
            for ts, desc, m in c["historial"]:
                print(f"  {ts} | {desc:25s} | ${m:,.2f}")

        elif op == "6":
            break
        else:
            print("Opción inválida.")

simulacion_banco()