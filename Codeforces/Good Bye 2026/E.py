import sys
import heapq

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
        m = ni()

        verts = na(n)

        adj = [[] for _ in range(n)]

        for _ in range(m):
            u = ni() - 1
            v = ni() - 1

            adj[u].append(v)
            adj[v].append(u)

        mx = max(verts)

        INF = float('inf')
        dist = [INF] * n

        pq = []

        for i in range(n):
            if verts[i] == mx:
                dist[i] = 0
                heapq.heappush(pq, (0, i))

        while pq:
            d, u = heapq.heappop(pq)

            if d != dist[u]:
                continue

            for v in adj[u]:

                temp = max(d + 1, mx - verts[v])

                if temp < dist[v]:
                    dist[v] = temp
                    heapq.heappush(pq, (temp, v))

        res = max(dist)

        out.append(res)

    for _ in range(ni()):
        solve()

    print("\n".join(map(str, out)))


if __name__ == "__main__":
    main()
