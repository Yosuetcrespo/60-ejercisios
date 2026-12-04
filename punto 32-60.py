def sistema_votacion():
    candidatos = {1: "Candidato A", 2: "Candidato B", 3: "Candidato C"}
    votos = {1: 0, 2: 0, 3: 0}
    nulos = 0
    total = 0

    print("Votación (1, 2, 3 o 'fin' para terminar):")
    while True:
        entrada = input("Voto: ").strip().lower()
        if entrada == "fin":
            break
        try:
            v = int(entrada)
        except ValueError:
            nulos += 1
            total += 1
            continue
        if v in votos:
            votos[v] += 1
        else:
            nulos += 1
        total += 1

    print("\n RESULTADOS")
    for k, nombre in candidatos.items():
        pct = (votos[k] / total * 100) if total else 0
        print(f"  {nombre}: {votos[k]} votos ({pct:.1f}%)")
    print(f"  Nulos: {nulos}")
    print(f"  Total: {total}")

    if total == 0:
        print("No hubo votos.")
        return

    max_votos = max(votos.values())
    ganadores = [candidatos[k] for k, v in votos.items() if v == max_votos]

    if len(ganadores) > 1:
        print(f"\n EMPATE entre: {', '.join(ganadores)} ({max_votos} votos)")
    else:
        print(f"\n GANADOR: {ganadores[0]} con {max_votos} votos")

sistema_votacion()