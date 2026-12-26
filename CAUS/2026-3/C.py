import sys
from math import sqrt

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    n, m = read_ints()
    planetas = []
    for _ in range(n):
        x, y, r = read_ints()
        planetas.append((x,y,r))
    disparos = read_ints()

    org = []
    for i in range(n):
        planeta = planetas[i]
        temp = [planeta[0]/ sqrt(planeta[1]**2 + planeta[0]**2), planeta[2], i]
        org.append(temp)
    org.sort()
    res = []
    for i in disparos:
        change = True
        for j in range(i, n):
            if org[j][1] == 1:
                org[j][1] = 0
                index = org[j][2]
                res.append((planetas[index][0], planetas[index][1]))
                change = False
                break
        if change:
            res = (0,0)
            break

    for i in res:
        print(i[0], i[1])
        
    pass

if __name__ == "__main__":
    solve()