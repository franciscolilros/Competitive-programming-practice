# https://codeforces.com/gym/106225/problem/D

import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    n = int(read())
    monsters = read_ints()

    monsters.sort()

    res = 0

    var = -1
    cont = 0

    for i in monsters:
        if i != var and var != -1:
            if cont >= var:
                res += cont-var
            else:
                res += cont
            cont = 1
            var = i
        else:
            var = i
            cont += 1

    if cont >= var:
        res += cont-var
    else:
        res += cont
    print(res)

if __name__ == "__main__":
    solve()