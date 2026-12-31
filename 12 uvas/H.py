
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
        while True:
            n = ni()

            if n == 0:
                break

            N = n - 1
            total = 0
            p = 1

            while p <= N:
                alto = N // (10 * p)
                actual = (N // p) % 10
                bajo = N % p

                for d in range(2, 10):
                    total += alto * p

                    if actual > d:
                        total += p
                    elif actual == d:
                        total += bajo + 1

                p *= 10

            out.append(str(total))

        print('\n'.join(out))

    solve()

if __name__ == "__main__":
    main()
