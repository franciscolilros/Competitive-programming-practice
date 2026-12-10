import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()

dirs = {"|":(0,1,0,1), "-":(1,0,1,0), "J":(1,1,0,0), "L":(0,1,1,0), "7":(1,0,0,1), "F":(0,0,1,1),"#":(0,0,0,0),".":(1,1,1,1)}
tubes = {(0, 1, 0, 1): '|', (1, 0, 1, 0): '-', (1, 1, 0, 0): 'J', (0, 1, 1, 0): 'L', (1, 0, 0, 1): '7', (0, 0, 1, 1): 'F'}
values = {"|":2,"-":3,"F":5,"7":7,"L":11,"J":13,"#":0,".":0}
dn = (0, -1, 0, 1)   # incremento de fila   (izq, arriba, der, abajo)
dm = (-1, 0, 1, 0)   # incremento de columna
inverses = {0:2,1:3,2:0,3:1}

n = m = 0
grid = []
state = []   # por arista: -1 desconocida, 0 no usada, 1 usada
ends = []    # por arista: (celda a, celda b)
adj = []     # por celda: lista de aristas posibles
deg = []     # aristas usadas por celda
other = []   # extremo opuesto del tramo de camino (solo vale en extremos)
used = 0     # aristas usadas en total
free = 0     # celdas que no son '#'
trail = []   # registro para deshacer
queue = []   # celdas pendientes de revisar


# Id de la arista de la celda (i,j) en la direccion t (-1 si no existe)
def edge(i, j, t):
    ni, nj = i + dn[t], j + dm[t]
    if ni < 0 or nj < 0 or ni >= n or nj >= m or grid[ni][nj] == "#":
        return -1
    if t == 0:
        return (i*m + j - 1)*2        # arista derecha de (i, j-1)
    if t == 1:
        return ((i-1)*m + j)*2 + 1    # arista inferior de (i-1, j)
    if t == 2:
        return (i*m + j)*2
    return (i*m + j)*2 + 1


# Fija una arista a 0 o 1. Devuelve False si hay contradiccion
def assign(e, val):
    global used
    if state[e] != -1:
        return state[e] == val
    a, b = ends[e]
    if val == 1:
        if deg[a] >= 2 or deg[b] >= 2:
            return False
        if other[a] == b:
            # cierra un ciclo: solo vale si es la ultima arista
            if used + 1 != free:
                return False
        else:
            oa, ob = other[a], other[b]
            trail.append((1, oa, other[oa]))
            trail.append((1, ob, other[ob]))
            other[oa] = ob
            other[ob] = oa
        deg[a] += 1
        deg[b] += 1
        used += 1
    state[e] = val
    trail.append((0, e, 0))
    queue.append(a)
    queue.append(b)
    return True


def undo(mark):
    global used
    while len(trail) > mark:
        kind, x, old = trail.pop()
        if kind == 1:
            other[x] = old
        else:
            if state[x] == 1:
                a, b = ends[x]
                deg[a] -= 1
                deg[b] -= 1
                used -= 1
            state[x] = -1


# Deducciones forzadas (equivale a tu check, pero sobre aristas)
def propagate():
    while queue:
        c = queue.pop()
        u = 0
        unk = []
        for e in adj[c]:
            if state[e] == 1:
                u += 1
            elif state[e] == -1:
                unk.append(e)
        if u > 2 or u + len(unk) < 2:
            queue.clear()
            return False
        if u == 2:
            for e in unk:
                if not assign(e, 0):
                    queue.clear()
                    return False
        elif u + len(unk) == 2:
            for e in unk:
                if not assign(e, 1):
                    queue.clear()
                    return False
    return True


def dfs():
    if used == free:
        return True
    # celda incompleta con menos aristas desconocidas (prefiere las de grado 1)
    best = None
    bestk = (99, 0)
    for c in range(n*m):
        if adj[c] and deg[c] < 2:
            unk = [e for e in adj[c] if state[e] == -1]
            k = (len(unk), -deg[c])
            if k < bestk:
                bestk = k
                best = unk[0]
    e = best
    mark = len(trail)
    for val in (1, 0):
        if assign(e, val) and propagate() and dfs():
            return True
        queue.clear()
        undo(mark)
    return False


def solve():
    global n, m, grid, state, ends, adj, deg, other, free
    while True:
        line = read()
        if not line:
            break
        grid.append(list(line))
    n = len(grid)
    m = len(grid[-1])

    state = [-1]*(n*m*2)
    ends = [None]*(n*m*2)
    for e in range(n*m*2):
        c = e // 2
        ends[e] = (c, c + 1 if e % 2 == 0 else c + m)
    adj = [[] for _ in range(n*m)]
    deg = [0]*(n*m)
    other = list(range(n*m))
    free = 0

    for i in range(n):
        for j in range(m):
            if grid[i][j] == "#":
                continue
            free += 1
            for t in range(4):
                e = edge(i, j, t)
                if e != -1:
                    adj[i*m + j].append(e)

    # Piezas ya conocidas: fijan sus aristas (usadas y no usadas)
    ok = True
    for i in range(n):
        for j in range(m):
            ch = grid[i][j]
            if ch == "." or ch == "#":
                continue
            for t in range(4):
                e = edge(i, j, t)
                if e != -1:
                    ok = ok and assign(e, dirs[ch][t])
    for i in range(n):
        for j in range(m):
            if grid[i][j] != "#":
                queue.append(i*m + j)
    ok = ok and propagate() and dfs()
    print(ok)
    if not ok: 
        return

    # Reconstruir el tablero a partir de las aristas
    res = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == "#":
                continue
            shape = []
            for t in range(4):
                e = edge(i, j, t)
                shape.append(1 if e != -1 and state[e] == 1 else 0)
            grid[i][j] = tubes[tuple(shape)]
            res += values[grid[i][j]]*(1 + i + j*1000)

    for i in range(n):
        print("".join(grid[i]))
    print(res)


if __name__ == "__main__":
    solve()