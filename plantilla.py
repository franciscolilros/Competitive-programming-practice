import sys
<<<<<<< HEAD
=======
# sys.setrecursionlimit(10**6)
>>>>>>> 721da0dbe54ef7ebdc97b5c20eb852d5cfe14449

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
        pass



    # si hay un solo caso: solve()
    for _ in range(ni()):  
        solve()

    print("\n".join(map(str, out)))

if __name__ == "__main__":
    main()