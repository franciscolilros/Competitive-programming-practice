import sys
# sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        f = 0
        n = int(read())
        s = read_ints()

        p = True
        for i in range(n-1):
            if abs(s[i] - s[i+1]) > 1:
                p = False
                break

        if not p:
            res.append(-1)
            continue

        k = 0
        for i in range(n):
            l = (i==0) or (s[i]<= s[i-1])
            r = (i==n-1) or (s[i]<= s[i+1])
            if l and r:
                k += 1
        res.append(k)
    for i in res:
        print(i)
        
    pass

if __name__ == "__main__":
    solve()