import sys
from collections import defaultdict
from collections import Counter
from collections import deque
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    dicc = defaultdict(set)
    res = (0, 100000000)
    vertices = set()
    while True:
        input = read()
        if not input:
            break
        v1, lista = input.split("-")
        lista = lista.split(",")
        vertices.add(int(v1))
        for i in lista:
            vertices.add(int(i))
            dicc[int(v1)].add(int(i))
            dicc[int(i)].add(int(v1))

    vertices = list(vertices)

#     for i in vertices:
#         temp = (i, excentricidad(dicc, i))
#         if temp[1] < res[1]:
#             res = temp
#     print(res)
#     pass
    dist1 = lejania(dicc, 1, 2026)
    dist2 = lejania(dicc, 2, 2026)
    dist3 = lejania(dicc, 3, 2026)
    temp1 = lejania(dicc, 1, 2)
    temp2 = lejania(dicc, 2, 3)
    temp3 = lejania(dicc, 3, 1)
    print(dist1, dist2, dist3)
    print(temp1, temp2, temp3)

# def excentricidad(g, v):
#     visitados = set()
#     queue = deque()
#     queue.append(v)
#     distancias = Counter()
#     distancias[v] = 0
#     while queue:
#         curr = queue[0]
#         queue.popleft()
#         for i in g[curr]:
#             if i not in visitados:
#                 visitados.add(i)
#                 queue.append(i)
#                 distancias[i] = distancias[curr] + 1
#     return distancias.most_common(1)[0][1]

def lejania(g, v, v2):
    visitados = set()
    visitados.add(v)
    queue = deque()
    queue.append(v)
    distancias = Counter()
    distancias[v] = 0
    while queue:
        curr = queue[0]
        queue.popleft()
        for i in g[curr]:
            if i not in visitados:
                visitados.add(i)
                queue.append(i)
                distancias[i] = distancias[curr] + 1
    return distancias[v2]

if __name__ == "__main__":
    solve()