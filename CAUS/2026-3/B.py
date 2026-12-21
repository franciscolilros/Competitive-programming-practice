import sys
from bisect import bisect_left

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n = int(read())
        if n>0:
            dinero = read_ints()
        else:
            dinero = []
        q = int(read())
        if q>0:
            productos = read_ints()
        else:
            productos = []

        temp = []
        dinero.sort()
        for i in range(len(productos)):
            pos = bisect_left(dinero, productos[i])
            if pos >= len(dinero):
                temp.append(-1)
            else:
                temp.append(abs(dinero[pos]-productos[i]))
        temp.append("---")
        res.append(temp)
    for i in res:
        for j in i:
            print(j)
    pass

if __name__ == "__main__":
    solve()