import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = []
    t=int(read())
    for _ in range(t):
        a,b=read_ints()
        res.append(mcd(a,b))
    for r in res:
        print(r)


def mcd(a, b):
    while b:
        a, b = b, a % b
    return a

if __name__ == "__main__":
    solve()