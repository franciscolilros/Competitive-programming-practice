#https://codeforces.com/contest/2292/problem/A

import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = []
    t = int(read())
    for _ in range(t):
        seta = set()
        setb = set()
        l, a ,b = read_ints()
        for i in range(l):
            seta.add((a*i)%l)
            setb.add((b*i)%l)
        z = seta.intersection(setb)
        res.append(len(z))

    for i in res:
        print(i)

if __name__ == "__main__":
    solve()