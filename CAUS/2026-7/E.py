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
        a = na(m)
        b = na(m)
        t = na(m)

        dp = [[0]*n] * m

        dp[0][0] = a[0] if b[0] == 0 else 0
        for j in range(1, m):
            dp[j][0] = a[j] if b[j] == 0 else dp[j-1][0]
        for i in range(n):
            for j in range(m):
                dp[j][i] = max(dp[j][i], a)



    # si hay un solo caso: solve()
    for _ in range(ni()):  
        solve()

    print("\n".join(map(str, out)))

if __name__ == "__main__":
    main()