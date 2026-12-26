import sys
# sys.setrecursionlimit(10**6)
from collections import defaultdict

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n = int(read())
        v = read_ints()
        g = defaultdict(set)
        leafs = set()
        for _ in range(n-1):
            a, b = read_ints()
            g[a].add(b)
            g[b].add(a)
            if len(g[a]) == 1:
                leafs.add(a)
            elif len(g[a]) == 2:
                leafs.remove(a)
            if len(g[b]) == 1:
                leafs.add(b)
            elif len(g[b]) == 2:
                leafs.remove(b)

        stack = list(leafs)
        while stack:
            i = stack.pop()
            if len(g[i]) != 1:
                continue
            (temp,) = g[i]
            if v[i-1] < v[temp-1]:
                g[temp].remove(i)
                del g[i]
                if len(g[temp]) == 1:
                    stack.append(temp)

        res.append(1 if n == 1 else len(g))
    for i in res:
        print(i)


    pass

if __name__ == "__main__":
    solve()