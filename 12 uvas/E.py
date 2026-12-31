import sys
from collections import Counter

def main():
    data = iter(sys.stdin.buffer.read().split())

    def ni():
        return int(next(data))

    def na(n):
        return [ni() for _ in range(n)]

    def ns():
        return next(data).decode()

    out = []

    def solve():
        while True:
            n = ni()
            if n == 0:
                for i in out:
                    print(i)
                break

            notas = na(n)

            c = Counter()
            m = 0
            for i, a in enumerate(notas):
                c[a-i] += 1
                if c[a-i] > m:
                    m = c[a-i]

            out.append(n-m)

            
        # Ejemplo: suma de un array. Sustituye por tu solución.
        # n = ni()
        # a = na(n)
        # out.append(sum(a))
        pass



    # si hay un solo caso: solve()
    # for _ in range(ni()):  
    solve()

if __name__ == "__main__":
    main()