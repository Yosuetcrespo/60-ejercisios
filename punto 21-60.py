def procesar_logs():
    logs = [
        "192.168.1.10 GET /index.html 200",
        "192.168.1.10 GET /admin 403",
        "10.0.0.5 POST /login 200",
        "192.168.1.20 GET /data 500",
        "10.0.0.5 GET /missing 404",
        "192.168.1.10 GET /api 200",
        "172.16.0.3 GET /secret 401",
        "172.16.0.3 POST /upload 500",
        "10.0.0.5 GET /home 200",
        "192.168.1.20 GET /error 404",
        "192.168.1.20 GET /error2 404",
        "192.168.1.10 GET /admin 403",
    ]

    total = 0
    exitosas = 0
    errores_por_ip = {}

    for linea in logs:
        partes = linea.split()
        if len(partes) < 4:
            continue

        ip = partes[0]

        try:
            codigo = int(partes[-1])
        except ValueError:
            continue

        total += 1

        if codigo == 200:
            exitosas += 1
        elif 400 <= codigo < 600:
            errores_por_ip[ip] = errores_por_ip.get(ip, 0) + 1

    porcentaje_exito = (exitosas / total * 100) if total > 0 else 0

    print("RESUMEN ESTADÍSTICO DE LOGS")
    print(f"Total de peticiones: {total}")
    print(f"Respuestas exitosas (200): {exitosas} ({porcentaje_exito:.2f}%)")
    print(f"Respuestas de error (4xx/5xx): {total - exitosas}")

    top3 = sorted(errores_por_ip.items(), key=lambda x: -x[1])[:3]
    print("\nTop 3 IPs con más errores:")
    for ip, count in top3:
        print(f"  {ip}: {count} errores")

    with open("resumen_logs.txt", "w", encoding="utf-8") as f:
        f.write("RESUMEN ESTADÍSTICO DE LOGS\n")
        f.write(f"Total peticiones: {total}\n")
        f.write(f"Exitosas: {exitosas} ({porcentaje_exito:.2f}%)\n")
        f.write("Top 3 IPs con errores:\n")
        for ip, count in top3:
            f.write(f"  {ip}: {count}\n")

    print("\nResumen exportado a 'resumen_logs.txt'")


procesar_logs()