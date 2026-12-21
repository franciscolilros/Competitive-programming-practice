import sys
from collections import deque
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

dn = (0, 1, 0, -1)
dm = (-1, 0, 1, 0)


def solve():
    inputs = []
    curr = []
    while True:
        line = read()
        if not line:
            if not curr:
                break
            inputs.append(curr)
            curr = []
        else:
            line = list(line)
            curr.append(line)

    for i in inputs:
        for j in i:
            print(j)


    mapas = []
    longitudes = []
    for t in range(len(inputs)):
        curr = inputs[t]
        n = len(curr)
        m = len(curr[0])

        separadores = []
        for j in range(m):
            cont = 0
            for i in range(n):
                if curr[i][j] == "#":
                    cont += 1
            if cont == n:
                separadores.append(j)
        longitudes.append(len(separadores)-1)
        s = 0
        for k in separadores[1:]:
            actual = []
            for i in range(n):
                actual.append(curr[i][s:k+1])
            mapas.append(actual)
            s = k
        
    
    for mapa in mapas:
        for i in mapa:
            print("".join(i))


    res = []
    for mapa in mapas:
        for i in range(len(mapa)):
            for j in range(len(mapa[0])):
                if mapa[i][j] == "@":
                    v = [i, j]
        
        visitados = set()
        res.append(bfs(mapa,visitados,v))

    print(res)
    print(longitudes)
    s = 0
    end = 1
    for l in longitudes:
        end *= sum(res[s:s+l])
        print(s)
        s += l
    print(end)


def bfs(mapa, visitados, v):
    n, m = len(mapa), len(mapa[0])
    cola = deque([(v[0], v[1], 0)])
    visitados.add((v[0], v[1]))
    while cola:
        i, j, d = cola.popleft()
        if mapa[i][j] == "S":
            return d
        for t in range(4):
            ni, nj = i + dn[t], j + dm[t]
            if 0 <= ni < n and 0 <= nj < m and (ni, nj) not in visitados and mapa[ni][nj] != "#":
                visitados.add((ni, nj))
                cola.append((ni, nj, d + 1))
    return -1

def opciones(mapa, i, j, visitados):
    res = []
    for t in range(4):
        if (i + dn[t], j + dm[t]) not in visitados and mapa[i + dn[t]][j + dm[t]] != "#":
            res.append((i +dn[t],j+dm[t]))
    return res


if __name__ == "__main__":
    solve()