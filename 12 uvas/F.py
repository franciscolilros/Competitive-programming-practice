import sys
from collections import defaultdict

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
            p = ni()
            if n == 0 and p == 0:
                for i in out:
                    print(i)
                break

            cad = ns()

            s = 0
            l = 0
            for i in cad:
                if i == ".":
                    s += 1
                else:
                    l += 1

            if p == 1:
                out.append(s)
            elif s == 0:
                out.append(0)
            else:
                res = 0
                ad = defaultdict(int)
                temp = 0
                for i in range(n):
                    if ad[i-p] == 1:
                        temp -= 1
                    if (cad[i] == "." and temp %2==0) or (cad[i] == "I" and temp%2==1):
                        res += 1
                        ad[i] = 1
                        temp += 1
                out.append(res)

        pass



    # si hay un solo caso: solve()
    solve()

if __name__ == "__main__":
    main()