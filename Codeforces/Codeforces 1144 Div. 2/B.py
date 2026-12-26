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
        n, m, l1, r1, l2, r2 = na(6)


        if l1 > l2:
            out.append("Cat")
        elif l1 == l2:
            if n > m+l1:
                out.append("Fish")
            else:
                out.append("Cat")
        else:
            if l1+1 > n:
                out.append("Cat")
            else:
                out.append("Fish")
        
        # t1 = (n) // l1+1

        # t2 = (m+l1) // l2+1

        # if t1 > t2:
        #     out.append("Fish")
        # else:
        #     out.append("Cat")

        
        pass



    # si hay un solo caso: solve()
    for _ in range(ni()):  
        solve()

    print("\n".join(map(str, out)))

if __name__ == "__main__":
    main()