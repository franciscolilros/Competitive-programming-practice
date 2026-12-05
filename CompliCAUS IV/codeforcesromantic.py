# https://vjudge.net/contest/755576#problem/L

import sys
import math

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    n = int(read())
    flowers = read_ints()
    
    orden = sorted(flowers)

    maximo = orden[-1] - orden[0]

    a = orden[0]
    b = orden[-1]

    repa = 0
    repb = 0
    for i in orden:
        if i == a:
            repa+=1
        else:
            break

    for i in orden[::-1]:
        if i == b:
            repb+=1
        else:
            break

    
    if maximo == 0:
        print(str(maximo) + " " + str(int((repa*(repa-1))/2)))
    else:
        print(str(maximo) + " " + str(repa*repb))

if __name__ == "__main__":
    solve()