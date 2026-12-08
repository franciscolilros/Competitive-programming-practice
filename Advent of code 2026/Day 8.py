import sys
import math
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    temp, seed = read().split()
    temp, temp1, start = read().split()
    temp, temp1, length = read().split()
    start = int(start)
    #PHASE 2:
    start = start + 100000000000000
    #
    length = int(length)
    total = start + length
    # chain = seed
    # print(total)
    # num = 1
    # while len(chain) < total:
    #     temp = chain[num-1:2*num-1]
    #     temp = temp[::-1]
    #     chain += temp
    #     num += 1
    # print(chain[start-1:total-1])

    res = []
    for i in range(start-1, total-1):
        temp = i

        while temp >= len(seed):
            num = temp - len(seed)
            raiz = (math.isqrt(8*num + 1) - 1) // 2
            bloque = raiz + 1
            pos = num - raiz*(raiz+1)//2
            temp = 2*bloque - 2 - pos
        res.append(seed[temp])
    print("".join(res))


if __name__ == "__main__":
    solve()
