from collections import deque

def bfs_camino(grafo, inicio, fin):
    if inicio == fin:
        return [inicio]
    visitados = {inicio}
    cola = deque([(inicio, [inicio])])
    while cola:
        nodo, camino = cola.popleft()
        for vecino in grafo.get(nodo, []):
            if vecino == fin:
                return camino + [vecino]
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append((vecino, camino + [vecino]))
    return None

def main_bfs():
    grafo = {
        "Ana":     ["Luis", "Sofía"],
        "Luis":    ["Ana", "Pedro", "Carla"],
        "Sofía":   ["Ana", "Carla"],
        "Pedro":   ["Luis", "Diego"],
        "Carla":   ["Luis", "Sofía", "Diego"],
        "Diego":   ["Pedro", "Carla"],
    }
    print("Usuarios:", list(grafo.keys()))
    inicio = input("Usuario origen: ").strip().title()
    fin = input("Usuario destino: ").strip().title()

    if inicio not in grafo or fin not in grafo:
        print("Usuario no encontrado.")
        return

    camino = bfs_camino(grafo, inicio, fin)
    if camino:
        print(f" Camino más corto ({len(camino)-1} saltos):")
        print("   " + " → ".join(camino))
    else:
        print(" No existe conexión entre ellos.")

main_bfs()