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
        v = ns()

        s = set(v)

        curr = None
        skip = False
        res = 0
        for i in range(len(v)):
            if skip:
                skip = False
                continue
            if curr == "R":
                res += 1
                curr = None
            elif curr == "B":
                if v[i] == "R":
                    if i < len(v)-1:
                        if v[i+1] == "R":
                            skip = True
                            res += 2
                            curr = None
                        else:
                            res += 1
                            curr = None
                    else:
                        res += 1
                        curr = None
                else:
                    res += 1
            else:
                curr = v[i]

        if curr:
            if curr == "B":
                res += 1
        
        out.append(res)
        pass



    # si hay un solo caso: solve()
    for _ in range(ni()):  
        solve()

    print("\n".join(map(str, out)))

if __name__ == "__main__":
    main()