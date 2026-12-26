import sys
from collections import defaultdict
# sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n, m, s = read_ints()
        branches = read_ints()
        pairs = defaultdict(set)
        
        for _ in range(m):
            a, b = read_ints()
            pairs[a-1].add(b-1)
            pairs[b-1].add(a-1)

        graph = defaultdict(set)

        for branch in range(n):
            for pair in pairs[branch]:
                u = branches[branch]
                v = branches[pair]
                if u >= v:
                    graph[branch].add(pair)
                    for b in pairs[pair]:
                        k = branches[b]
                        if (k-u) <= (u-v):
                            graph[branch].add(b)

        
        
    pass

if __name__ == "__main__":
    solve()