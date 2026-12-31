import sys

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
        # Ejemplo: suma de un array. Sustituye por tu solución.
        # n = ni()
        # a = na(n)
        # out.append(sum(a))
        p = ns()

        res = 0
        for i in p:
            if i == "x":
                res+= 1
        out.append(res)



    # si hay un solo caso: solve()
    for _ in range(ni()):  
        solve()

    print("\n".join(map(str, out)))

if __name__ == "__main__":
    main()