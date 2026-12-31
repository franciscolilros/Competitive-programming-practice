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
        while True:
            n = ni()

            if n == 0:
                for i in out:
                    print(i)
                break

            nums = na(n)

            nums.sort()

            s = 0
            p = 0
            tam = nums[0]
            while p < n:
                if tam + s < nums[p]:
                    tam += nums[p] - s - tam
                s += nums[p]
                p += 1

            out.append(tam)
        pass



    # si hay un solo caso: solve()
    # for _ in range(ni()):  
    solve()

if __name__ == "__main__":
    main()