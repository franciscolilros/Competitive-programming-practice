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
        n, m = na(2)
        x, y = na(2)

        if x == n or y == m or x == 1 or y == 1:
            out.append("Alice")
        else:
            temp = n*m - 5
            if temp % 2 == 0:
                out.append("Bob")
            else:
                out.append("Alice")
        pass



    # si hay un solo caso: solve()
    for _ in range(ni()):  
        solve()

    print("\n".join(map(str, out)))

if __name__ == "__main__":
    main()