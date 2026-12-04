import heapq

def dijkstra(grafo, origen):
    dist = {n: float("inf") for n in grafo}
    prev = {n: None for n in grafo}
    dist[origen] = 0
    cola = [(0, origen)]

    while cola:
        d, u = heapq.heappop(cola)
        if d > dist[u]:
            continue
        for v, w in grafo[u].items():
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                heapq.heappush(cola, (dist[v], v))
    return dist, prev

def reconstruir(prev, origen, destino):
    camino = []
    actual = destino
    while actual is not None:
        camino.append(actual)
        if actual == origen:
            break
        actual = prev[actual]
    return camino[::-1]

def main_dijkstra():
    grafo = {
        "Bogotá":     {"Medellín": 420, "Cali": 460, "Bucaramanga": 400},
        "Medellín":   {"Bogotá": 420, "Cali": 420, "Cartagena": 680},
        "Cali":       {"Bogotá": 460, "Medellín": 420, "Cartagena": 950},
        "Bucaramanga":{"Bogotá": 400, "Cartagena": 620},
        "Cartagena":  {"Medellín": 680, "Cali": 950, "Bucaramanga": 620},
    }
    origen = input("Ciudad origen: ").strip().title()
    destino = input("Ciudad destino: ").strip().title()
    if origen not in grafo or destino not in grafo:
        print("Ciudad no existe.")
        return

    dist, prev = dijkstra(grafo, origen)
    if dist[destino] == float("inf"):
        print(" No hay ruta.")
        return
    camino = reconstruir(prev, origen, destino)
    print(f"\nDistancia mínima: {dist[destino]} km")
    print("Ruta: " + " → ".join(camino))

main_dijkstra()