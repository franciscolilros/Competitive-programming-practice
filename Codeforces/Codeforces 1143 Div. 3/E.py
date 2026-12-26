import sys
# sys.setrecursionlimit(10**6
from collections import Counter

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        actions = []
        n = int(read())
        for _ in range(n):
            s = read().split()
            if s[0] == "S":
                actions.append("S")
            else:
                actions.append(int(s[-1]))

        dicc = {1:1}
        s = 1
        d = 0
        ans = 0
        for i in actions:
            if i == "S":
                s = -s
            else:
                d += s*i

            key = (2* d + (s == 1))
            c = dicc.get(key, 0)
            ans += c
            dicc[key] = c + 1
        res.append(ans)
    for i in res:
        print(i)

        
        

        
    pass

if __name__ == "__main__":
    solve()