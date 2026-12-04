import csv

def procesar_csv():
    datos = [
        ["Ana", "Matemáticas", 4.5],
        ["Ana", "Física", 3.2],
        ["Luis", "Matemáticas", 2.8],
        ["Luis", "Física", 3.9],
        ["Sofía", "Matemáticas", 3.7],
        ["Sofía", "Física", 2.5],
        ["Pedro", "Matemáticas", 4.0],
        ["Pedro", "Física", 4.1],
    ]
    with open("notas.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["nombre", "materia", "nota"])
        writer.writerows(datos)

    promedios_est = {}
    materias = {}

    with open("notas.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for fila in reader:
            nombre = fila["nombre"]
            materia = fila["materia"]
            nota = float(fila["nota"])

            promedios_est.setdefault(nombre, []).append(nota)

            materias.setdefault(materia, {"aprobados": 0, "reprobados": 0})
            if nota >= 3.0:
                materias[materia]["aprobados"] += 1
            else:
                materias[materia]["reprobados"] += 1

    print("PROMEDIO POR ESTUDIANTE")
    for nombre, notas in promedios_est.items():
        print(f"  {nombre}: {sum(notas)/len(notas):.2f}")

    print("\n RESULTADOS POR MATERIA ")
    with open("reporte.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["materia", "aprobados", "reprobados"])
        for m, datos in materias.items():
            print(f"  {m}:{datos['aprobados']} | {datos['reprobados']}")
            writer.writerow([m, datos["aprobados"], datos["reprobados"]])

    print("\n Reporte exportado a 'reporte.csv'.")

procesar_csv()