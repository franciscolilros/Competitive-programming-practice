import sys
sys.setrecursionlimit(10**6)
from collections import Counter

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    v, a = read_ints()
    adyacencia = dict()
    dicc = Counter()
    vertices = []
    for _ in range(v):
        vertice = read()
        adyacencia[vertice] = set()
        vertices.append(vertice)
    for _ in range(a):
        v1, v2 =  read().split()
        adyacencia[v1].add(v2)
        if v1 in adyacencia[v2]:
            dicc[v1] += 1
            dicc[v2] += 1



    if a == 0:
        vertices.sort()
        print(vertices[0])
    else:
        res = []
        nummax = dicc.most_common(1)[0][1]
        for i in dicc.items():
            if i[1] == nummax:
                res.append(i[0])
        res.sort()
        print(res[0])
    pass

if __name__ == "__main__":
    solve()