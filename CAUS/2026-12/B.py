import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    v, a = read_ints()
    adyacencia = dict()
    vertices = set()
    for _ in range(v):
        vertice = read()
        adyacencia[vertice] = set()
        vertices.add(vertice)
    for _ in range(a):
        v1, v2 =  read().split()
        adyacencia[v1].add(v2)
        adyacencia[v2].add(v1)

    if "Pablo" not in vertices:
        print("IMPOSIBLE")
    vis = dfs(adyacencia, "Pablo", set())
    if "Kenny" in vis:
        print("POSIBLE")
    else:
        print("IMPOSIBLE")

    
#Hacer con iteracion
def dfs(g, v, visitados):
    visitados.add(v)
    for i in list(g[v]):
        if i not in visitados:
            dfs(g, i, visitados)
    return visitados

if __name__ == "__main__":
    solve()