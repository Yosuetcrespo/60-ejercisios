def resolver_laberinto(laberinto):
    filas, cols = len(laberinto), len(laberinto[0])
    inicio = fin = None
    for i in range(filas):
        for j in range(cols):
            if laberinto[i][j] == "S":
                inicio = (i, j)
            elif laberinto[i][j] == "E":
                fin = (i, j)

    camino = []
    visitados = set()

    def dfs(pos):
        if pos == fin:
            camino.append(pos)
            return True
        i, j = pos
        if not (0 <= i < filas and 0 <= j < cols):
            return False
        if pos in visitados or laberinto[i][j] == "1":
            return False
        visitados.add(pos)
        camino.append(pos)
        for di, dj in ((1,0),(-1,0),(0,1),(0,-1)):
            if dfs((i+di, j+dj)):
                return True
        camino.pop()
        return False

    if inicio and fin and dfs(inicio):
        for (i, j) in camino:
            if laberinto[i][j] not in ("S", "E"):
                laberinto[i][j] = "*"
        return True
    return False

def main_laberinto():
    lab = [
        ["S","0","0","0","1","0","0","0"],
        ["1","1","0","1","1","0","1","0"],
        ["0","0","0","0","0","0","1","0"],
        ["0","1","1","1","1","0","1","0"],
        ["0","0","0","0","1","0","0","0"],
        ["1","1","0","1","1","1","1","0"],
        ["0","0","0","0","0","0","0","0"],
        ["0","1","1","1","1","1","1","E"],
    ]
    print("Laberinto original:")
    for f in lab:
        print("  " + " ".join(f))
    if resolver_laberinto(lab):
        print("\n Camino encontrado:")
        for f in lab:
            print("  " + " ".join(f))
    else:
        print(" Sin solución.")

main_laberinto()