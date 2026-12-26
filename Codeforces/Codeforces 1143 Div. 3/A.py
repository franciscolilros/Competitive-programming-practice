# https://codeforces.com/contest/2305/problem/A

import sys
# sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        a, d, l, r, k = read_ints()
        cont = 0
        times = 0
        if a in range(l, r+1):
            cont = r+1
        else:
            cont = a
        times += 1
        while times < k:
            if cont + d in range(l, r+1):
                cont = r + 1
                times += 1
            else:
                cont += d
                times += 1
        res.append(cont)
    for i in res:
        print(i)

if __name__ == "__main__":
    solve()