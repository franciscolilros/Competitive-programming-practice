import sys

def main():
    def tokens():
        buf = b""
        while True:
            chunk = sys.stdin.buffer.read(65536)
            if not chunk:
                if buf:
                    yield from buf.split()
                break
            buf += chunk
            parts = buf.split()
            if chunk[-1:].isspace():
                buf = b""
                yield from parts
            else:
                buf = parts.pop()
                yield from parts

    data = tokens()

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
                for i in out:
                    print(i)
                break

            dp = [0] * 51
            mejor = 0
            ans = 0

            for i in range(n):
                idx = i % 51
                if dp[idx] > mejor:
                    mejor = dp[idx]
                dp[idx] = 0

                x = ni()
                if x:
                    cand = mejor + x
                    if cand > ans:
                        ans = cand
                    if i + x < n:
                        nxt = (i + x) % 51
                        if cand > dp[nxt]:
                            dp[nxt] = cand

            out.append(ans)

    # si hay un solo caso: solve()
    solve()

if __name__ == "__main__":
    main()