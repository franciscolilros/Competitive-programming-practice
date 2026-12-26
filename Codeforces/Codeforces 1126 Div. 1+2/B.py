# https://codeforces.com/contest/2271/problem/B

import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = []
    T = int(read())
    for _ in range(T):
        n, k = read_ints()
        cards = read_ints()
        cards.sort()
        cantidades = [0] * (n+2)

        for i in range(0, len(cards)):
            cantidades[cards[i]] += 1
        p = 0
        while cantidades[p] >= 2*k:
            p+=1
        res.append("YES" if cantidades[p] == 2 *k-1 else "NO")
    print("\n".join(res))

    pass



if __name__ == "__main__":
    solve()