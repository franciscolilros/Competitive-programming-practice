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
            l = na(n)
            if n == 3:
                out.append(l[0]+l[2])
                continue
            m = max(l)

            i = l.index(m)
            s1 = 0
            if i > 0 and i < len(l)-1:
                s1 = l[i-1] + l[i+1]
            temp = []
            for j in range(len(l)):
                if j not in [i-1, i, i+1]:
                    temp.append(l[j])
            res = m + max(temp)

            res = max(s1, res)

            
            out.append(res)
            pass



    # si hay un solo caso: solve()
    # for _ in range(ni()):  
    solve()


if __name__ == "__main__":
    main()