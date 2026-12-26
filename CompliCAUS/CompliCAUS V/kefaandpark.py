# https://codeforces.com/problemset/problem/580/C

import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))


def g(V, E):
    AL = [[] for _ in range(V)]
    for _ in range(E):
        u, v = map(int, sys.stdin.readline().split())
        AL[u-1].append(v-1)
        AL[v-1].append(u-1)
    return AL

def dfs(g, s, gatos, m):
    #print(g)
    seen = [False] * len(g)
    seen[s] = True
    contador = [0]*len(g)
    contador[s] = gatos[s]
    stack = [s]
    res = 0
    while stack:
        u = stack.pop()

        #print(contador[u], u, "contador")

        if contador[u] > m:
            continue


        if len(g[u]) == 1 and u != s:
            res += 1

        for v in g[u]:
            if not seen[v]:
                seen[v] = True  
                contador[v] = (contador[u] + 1) if gatos[v] else 0
                stack.append(v)
    return res

def solve():
    n, m = read_ints()
    gatos = read_ints()

    grafo = g(n, n-1)
    res = dfs(grafo, 0, gatos, m)

    print(res)

if __name__ == "__main__":
    solve()