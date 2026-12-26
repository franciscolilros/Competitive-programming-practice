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
        v = read_ints()

        ans = 0
        L = 0
        m = 100000000000000
        p = 0
        while p < len(v):
            if v[p] < m:
                m = v[p]
            L += 1

            if m <= L:
                ans += 1
                m = 1000000000000000
                L = 0
            p += 1

        res.append(ans)
    for i in res:
        print(i)
        
    pass

if __name__ == "__main__":
    solve()