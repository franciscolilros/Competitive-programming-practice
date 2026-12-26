# https://codeforces.com/problemset/problem/279/B

import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    n, t = read_ints()
    books = read_ints()

    maximo = 0
    leidos = 0
    tiempo_res = t
    puntero = 0

    for i in range(len(books)):
        if tiempo_res >= books[i]:
            tiempo_res -= books[i]
            leidos += 1
            if leidos > maximo:
                maximo = leidos
            
        else:
            while tiempo_res < books[i] and puntero < i:
                tiempo_res += books[puntero]
                puntero += 1
                leidos -= 1
            if tiempo_res >= books[i]:
                leidos += 1
                tiempo_res -= books[i]
                if leidos > maximo:
                    maximo = leidos
            else:
                puntero += 1


    print(maximo)


if __name__ == "__main__":
    solve()