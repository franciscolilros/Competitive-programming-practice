import sys
# sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = []
    dicc = dict()
    t = int(read())
    for n in range(13):
        for k in range(n+1):
            dicc[(n, k)] = S(n, k)

    for _ in range(t):
        n, k = read_ints()
        num = dicc[(n, k)] if (n, k) in dicc else S(n, k)
        res.append(num)

    for i in res:
        print(i)

    pass


def S(n, k):
    if n == 0 and k == 0:
        return 1
    elif k == 0:
        return 0
    elif k > n:
        return 0
    else:
        return (n-1)*S(n-1, k) + S(n-1,k-1)

if __name__ == "__main__":
    solve()