# https://codeforces.com/gym/106225/problem/C

import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []

    for _ in range(t):
        n, k = read_ints()
        parejas = []
        for i in range(n):
            par = read()
            if not par in parejas:
                parejas.append(par)

        solucion = ""
        for i in parejas:
            solucion += i + " "

        res.append(solucion)

    print(res)

    #TODO

if __name__ == "__main__":
    solve()