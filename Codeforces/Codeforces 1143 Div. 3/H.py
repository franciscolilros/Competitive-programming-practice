import sys
# sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n, k = read_ints()
        a = read_ints()
        b = read_ints()


        tools = []
        for i in range(len(a)):
            tools.append(min(a[i], b[i]))

        tools.sort()

        for i in range(len(tools)):
            pass
    pass

if __name__ == "__main__":
    solve()