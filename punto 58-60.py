import random

def simular_mm1(n_clientes=20, media_llegada=5, media_servicio=4):
    t_actual = 0
    t_libre = 0
    esperas = []
    en_sistema = []
    cola_max = 0
    cola_actual = 0
    ocupado_hasta = 0
    tiempo_ocupado = 0

    for _ in range(n_clientes):
        t_actual += random.expovariate(1/media_llegada)
        llegada = t_actual

        if llegada < ocupado_hasta:
            espera = ocupado_hasta - llegada
            cola_actual += 1
            cola_max = max(cola_max, cola_actual)
            inicio_servicio = ocupado_hasta
        else:
            espera = 0
            cola_actual = 0
            inicio_servicio = llegada

        servicio = random.expovariate(1/media_servicio)
        ocupado_hasta = inicio_servicio + servicio
        tiempo_ocupado += servicio
        esperas.append(espera)
        en_sistema.append(espera + servicio)

    util = tiempo_ocupado / ocupado_hasta * 100 if ocupado_hasta else 0
    print(f"\n RESULTADOS M/M/1 ")
    print(f"Clientes simulados:      {n_clientes}")
    print(f"Espera promedio:         {sum(esperas)/n_clientes:.2f} min")
    print(f"Tiempo en sistema prom.: {sum(en_sistema)/n_clientes:.2f} min")
    print(f"Longitud máxima de cola: {cola_max}")
    print(f"Utilización del servidor:{util:.1f}%")

simular_mm1()