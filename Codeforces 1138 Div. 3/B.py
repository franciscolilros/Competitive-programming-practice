#https://codeforces.com/contest/2292/problem/B

import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n, k, p = read_ints()
        nums = read_ints()
        nums.sort()
        total = 0

        cont = 0
        suma = 0
        for i in nums:
            suma += i
            if suma > p:
                total += suma
                suma = 0
                cont = 0
            else:
                cont += 1

            if cont == k:
                total += p
                suma = 0
                cont = 0

        total += suma

        res.append(total)
    for i in res:
        print(i)

if __name__ == "__main__":
    solve()