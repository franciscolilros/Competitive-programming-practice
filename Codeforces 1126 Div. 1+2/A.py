# https://codeforces.com/contest/2271/problem/A

import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    T = int(read())
    res = []
    for _ in range(T):
        a, b = read_ints()

        if abs(b)-a >= 2:
            res.append(-1)
        elif abs(b) >= a:
            res.append(abs(b))
        elif a % 2 == 1:
            if abs(b) % 2 == 1:
                res.append(a)
            else:
                res.append(a+1)
        else:
            if abs(b) % 2 == 1:
                res.append(a+1)
            else:
                res.append(a)
    for i in res:
        print(i)

if __name__ == "__main__":
    solve()