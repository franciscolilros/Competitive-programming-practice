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
        res = []
        n, q = na(2)
        r = na(n)
        minimos = [(v, i) for i, v in enumerate(r)]
        maximos = [(-v, i) for i, v in enumerate(r)]
        heapq.heapify(maximos)
        heapq.heapify(minimos)

        for _ in range(q):
            a = int(next(data))
            if a == 1:
                p, v = na(2)
                p -= 1

                if v != r[p]:
                    r[p] = v
                    heapq.heappush(minimos, (v, p))
                    heapq.heappush(maximos, (-v, p))
            else:
                x = ni()

                while minimos[0][0] != r[minimos[0][1]]:
                    heapq.heappop(minimos)
                while -maximos[0][0] != r[maximos[0][1]]:
                    heapq.heappop(maximos)

                min_val, min_i = minimos[0]
                max_val, max_i = maximos[0]
                max_val = -max_val

                if x < min_val or x > max_val:
                    res.append(-1)
                elif min_val == max_val:
                    res.append(1)
                else:
                    if min_i < max_i:
                        left, right = min_i, max_i
                        while right - left > 1:
                            mid = (left + right) // 2
                            if r[mid] <= x:
                                left = mid
                            else:
                                right = mid
                    else:
                        left, right = max_i, min_i
                        while right - left > 1:
                            mid = (left + right) // 2
                            if r[mid] >= x:
                                left = mid
                            else:
                                right = mid
                    res.append(left + 1)
        out.extend(res)

    for _ in range(ni()):
        solve()

    print("\n".join(map(str, out)))


if __name__ == "__main__":
    main()