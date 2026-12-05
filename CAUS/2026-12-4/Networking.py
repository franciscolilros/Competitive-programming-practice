import sys
from collections import Counter
from collections import defaultdict

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    v, a = read_ints()
    dicc = Counter()
    vertices = []
    adyacencia = dict()
    for i in range(v):
        v1 = read()
        vertices.append(v1)
        adyacencia[v1] = set()
    for i in range(a):
        v1, v2 = read().split()
        print(v1)
        print(v2)
        adyacencia[v1].add[v2]


    for i in vertices:
        for j in vertices:
            if i != j and (j in adyacencia[i]) and (i in adyacencia[j]):
                dicc[i] += 1
                dicc[j] += 1


    if adyacencia == {}:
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

if __name__ == "__main__":
    solve()