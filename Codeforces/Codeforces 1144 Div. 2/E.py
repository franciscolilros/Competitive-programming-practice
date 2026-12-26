import sys

def main():
    def ni():
        line = sys.stdin.readline().strip()
        if not line or line == "-1":
            sys.exit(0)
        return int(line)

    def ask(i, j):
        print(f"? {i} {j}", flush=True)
        return ni()

    def solve():
        n = ni()
        s0, s1 = [], []

        for i in range(2, n + 1):
            if ask(1, i) == 1:
                s1.append(i)
            else:
                s0.append(i)

        if not s0:
            print("! 1", flush=True)
            return

        while len(s1) > 1:
            x, y = s1[-1], s0[-1]
            if ask(x, y) == 0:
                s1.pop()
            else:
                if len(s0) == 1:
                    print(f"! {x}", flush=True)
                    return
                s0.pop()

        print(f"! {s1[0]}", flush=True)

    for _ in range(ni()):
        solve()

if __name__ == "__main__":
    main()