import sys
# sys.setrecursionlimit(10**6)
from collections import defaultdict


input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n, m = read_ints()
        capas = defaultdict(set)
        for _ in range(n):
            layer = read()
            c = 0
            for i in layer:
                if i == "#":
                    c += 1
            layer = tuple(layer)
            capas[c].add(layer)
        f = "YES"
        for i in capas.items():
            if len(i[1]) > 1:
                f = "NO"
                break


        if f == "NO":
            res.append(f)
        else:
            cons = capas.keys()
            # print(cons)
            cons = list(cons)
            # print(cons)
            cons.sort()
            cons = cons[::-1]
            bricks = set()
            temp = list(capas[cons[0]])[0]
            for i in range(len(temp)):
                if temp[i] == "#":
                    bricks.add(i)

            for i in cons:
                temp = list(capas[i])[0]
                bricks_temp = set()
                for i in range(len(temp)):
                    if temp[i] == "#":
                        bricks_temp.add(i)
                        if i not in bricks:
                            f = "NO"
                bricks = bricks_temp
            res.append(f)

    for i in res:
        print(i)
    pass

if __name__ == "__main__":
    solve()