from collections import Counter
import heapq
import sys
# sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n = int(read())
        frogs = read_ints()
        moves = 0
        s = Counter(frogs)
        pq = list(s.keys())
        heapq.heapify(pq)
        while pq:
            x = heapq.heappop(pq)
            cont = s.pop(x)
            if cont <= 1:
                continue
            if (x & (x - 1)) == 0:
                if not pq:
                    moves += cont * (cont - 1) // 2
                    break
                salto = (pq[0] - 1).bit_length() - x.bit_length() + 1
                pasos = min(cont - 1, salto)
                moves += (2 * cont - 1 - pasos) * pasos // 2
                cont -= pasos
                temp = x << pasos
            else:
                moves += cont - 1
                cont -= 1
                temp = x + menor_potencia_de_2(x)
            if temp not in s:
                s[temp] = cont
                heapq.heappush(pq, temp)
            else:
                s[temp] += cont
        res.append(moves)
    for i in res:
        print(i)

def menor_potencia_de_2(n):
    return n & -n

if __name__ == "__main__":
    solve()