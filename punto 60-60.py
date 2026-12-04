import json, os
from datetime import datetime, timedelta

def sistema_biblioteca():
    archivo = "biblioteca.json"
    datos = {"libros": {}, "usuarios": {}, "prestamos": []}

    if os.path.exists(archivo):
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
        print(" Datos cargados.")

    def guardar():
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)

    while True:
        print("\n BIBLIOTECA")
        print("1.Registrar libro  2.Registrar usuario  3.Prestar")
        print("4.Devolver  5.Catálogo  6.Préstamos activos  7.Estadísticas  8.Salir")
        op = input("Opción: ")

        if op == "1":
            cod = input("Código: ").strip().upper()
            if cod in datos["libros"]:
                print("Ya existe.")
                continue
            datos["libros"][cod] = {
                "titulo": input("Título: ").strip(),
                "autor": input("Autor: ").strip(),
                "disponible": True,
                "prestamos": 0,
            }
            print(" Libro registrado.")

        elif op == "2":
            uid = input("ID usuario: ").strip()
            if uid in datos["usuarios"]:
                print("Ya existe.")
                continue
            datos["usuarios"][uid] = {"nombre": input("Nombre: ").strip(), "prestamos": 0}
            print(" Usuario registrado.")

        elif op == "3":
            cod = input("Código libro: ").strip().upper()
            uid = input("ID usuario: ").strip()
            if cod not in datos["libros"] or uid not in datos["usuarios"]:
                print("Libro o usuario no existe.")
                continue
            if not datos["libros"][cod]["disponible"]:
                print(" Libro no disponible.")
                continue
            hoy = datetime.now()
            fecha_dev = hoy + timedelta(days=14)
            datos["libros"][cod]["disponible"] = False
            datos["libros"][cod]["prestamos"] += 1
            datos["usuarios"][uid]["prestamos"] += 1
            datos["prestamos"].append({
                "libro": cod, "usuario": uid,
                "fecha": hoy.strftime("%Y-%m-%d"),
                "devolucion": fecha_dev.strftime("%Y-%m-%d"),
            })
            print(f" Préstamo registrado. Devolver antes del {fecha_dev.strftime('%Y-%m-%d')}.")

        elif op == "4":
            cod = input("Código libro a devolver: ").strip().upper()
            for i, p in enumerate(datos["prestamos"]):
                if p["libro"] == cod:
                    datos["libros"][cod]["disponible"] = True
                    datos["prestamos"].pop(i)
                    print("Devolución registrada.")
                    break
            else:
                print(" No hay préstamo activo con ese código.")

        elif op == "5":
            if not datos["libros"]:
                print("Catálogo vacío.")
            else:
                for cod, l in datos["libros"].items():
                    estado = "" if l["disponible"] else ""
                    print(f"  {estado} {cod} | {l['titulo']} — {l['autor']} "
                          f"(préstamos: {l['prestamos']})")

        elif op == "6":
            if not datos["prestamos"]:
                print("Sin préstamos activos.")
            else:
                for p in datos["prestamos"]:
                    print(f"  {p['libro']} → {p['usuario']} "
                          f"(desde {p['fecha']}, vence {p['devolucion']})")

        elif op == "7":
            print("\n ESTADÍSTICAS")
            if datos["libros"]:
                top = sorted(datos["libros"].items(),
                             key=lambda x: -x[1]["prestamos"])[:3]
                print("Top 3 libros más prestados:")
                for cod, l in top:
                    print(f"  {cod} - {l['titulo']}: {l['prestamos']}")
            if datos["usuarios"]:
                top_u = sorted(datos["usuarios"].items(),
                               key=lambda x: -x[1]["prestamos"])[:3]
                print("Top 3 usuarios más activos:")
                for uid, u in top_u:
                    print(f"  {uid} - {u['nombre']}: {u['prestamos']}")
            print(f"Total libros: {len(datos['libros'])}")
            print(f"Total usuarios: {len(datos['usuarios'])}")
            print(f"Préstamos activos: {len(datos['prestamos'])}")

        elif op == "8":
            guardar()
            print(" Guardado. Saliendo...")
            break
        else:
            print("Opción inválida.")

sistema_biblioteca()