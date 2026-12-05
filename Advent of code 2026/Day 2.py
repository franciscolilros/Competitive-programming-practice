import sys
from collections import *

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    long = "roygbv"
    run = read()
    pointer = 0
    res = 0
    # for i in run:
    #     index = long.index(i)
        
    #     if pointer < index:
    #         res += index - pointer
    #         pointer = index
    #     elif pointer == index:
    #         res += 6
    #     else:
    #         res += 6 - pointer + index
    #         pointer = index
    #     print(index, res)
    # print(res)
    dicc = defaultdict(int)
    for i in run:
        dicc[i] += 1
    res += 6*dicc["r"]
    for i in range(len(long)-1, 0, -1):
        if dicc[long[i]] > 0:
            if pointer < i:
                res += i - pointer
            else:
                res += 6 - pointer + i
            res += (dicc[long[i]]-1)*6
            pointer = i
        
    print(res)
    pass

if __name__ == "__main__":
    solve()