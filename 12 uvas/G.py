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
            m = ni()
            if n == 0 and m == 0:
                for i in out:
                    print(i)
                break

            g = []
            for _ in range(m):
                g.append(list(ns()))

            if n == 1:
                out.append("SEGURO")
                continue

            vis = [[False] * n for _ in range(m)]
            vis[0][0] = True
            stack = [(0, 0, -1, -1)]
            ciclo = False

            while stack and not ciclo:
                r, c, pr, pc = stack.pop()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n - 1 and g[nr][nc] == 'X':
                        if nr == pr and nc == pc:
                            continue
                        if vis[nr][nc]:
                            ciclo = True
                            break
                        vis[nr][nc] = True
                        stack.append((nr, nc, r, c))

            out.append("NO SEGURO" if ciclo else "SEGURO")

    solve()

if __name__ == "__main__":
    main()