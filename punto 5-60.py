def reporte_asistencia():
    empleados = []
    horas = []
    print("Registro de 10 empleados (hora en minutos, ej. 480 = 8:00 AM):")
    for i in range(10):
        nombre = input(f"Nombre empleado {i+1}: ").strip()
        while True:
            try:
                hora = int(input(f"Hora de llegada de {nombre} (minutos): "))
                if hora < 0:
                    print("Hora inválida.")
                    continue
                break
            except ValueError:
                print("Valor inválido.")
        empleados.append(nombre)
        horas.append(hora)
    
    HORA_OFICIAL = 480
    TOLERANCIA = 490
    
    retrasados_graves = []
    impuntuales = 0
    
    print("\nREPORTE DE ASISTENCIA ")
    for nombre, hora in zip(empleados, horas):
        if hora <= HORA_OFICIAL:
            estado = "A tiempo"
        elif hora <= TOLERANCIA:
            estado = "Con tolerancia"
            impuntuales += 1
        else:
            estado = "Con retraso"
            impuntuales += 1
            if hora - HORA_OFICIAL > 15:
                retrasados_graves.append((nombre, hora - HORA_OFICIAL))
        
        hh = hora // 60
        mm = hora % 60
        print(f"{nombre:20s} | Llegada: {hh:02d}:{mm:02d} | {estado}")
    
    porcentaje = (impuntuales / len(empleados)) * 100
    print(f"\nPorcentaje de impuntualidad: {porcentaje:.1f}%")
    
    if retrasados_graves:
        print("\nEmpleados con retraso > 15 min:")
        for nombre, retraso in sorted(retrasados_graves, key=lambda x: -x[1]):
            print(f"  {nombre}: {retraso} minutos de retraso")
    else:
        print("\nNo hay retrasos superiores a 15 minutos.")

reporte_asistencia()