# https://codeforces.com/contest/2261/problem/A

import sys
# sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n = int(read())
        s = read()

        lista = list(s)

        cont = 0
        for i in lista:
            if i == "1":
                cont += 1
        if cont == 1:
            res.append(0)
        elif cont == 2:
            res.append(1)
        else:
            for i in range(len(lista)):
                if lista[i] == "1":
                    index1 = i
                    break
            for i in range(len(lista)-1, -1, -1):
                if lista[i] == "1":
                    index2 = i
                    break
            res.append(index2-index1)
    for i in res:
        print(i)

if __name__ == "__main__":
    solve()