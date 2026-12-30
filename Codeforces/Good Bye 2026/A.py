# https://codeforces.com/contest/2301/problem/A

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
        n = ni()
        v = na(n)

        res = 0
        cont = False
        for m in range(len(v)-1, -1, -1):
            cont = False
            for i in range(m):
                if cont:
                    break
                for j in range(m):
                    if v[i] + v[j] == v[m]:
                        res += 1
                        cont = True
                        break
        out.append(res)
        pass



    # si hay un solo caso: solve()
    for _ in range(ni()):  
        solve()

    print("\n".join(map(str, out)))

if __name__ == "__main__":
    main()