import sys
from array import array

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
    BIT = [1 << i for i in range(32)]

    def check(mid, events, k, d):
        cnt = [0] * 1001
        m1 = [0] * 32
        m0 = 0
        cur = mid
        usados = 0
        for ev in events:
            if ev > 0:
                c = cnt[ev]
                cnt[ev] = c + 1
                if not c:
                    b = ev >> 5
                    m1[b] |= BIT[ev & 31]
                    m0 |= BIT[b]
                cur -= d
            else:
                cur += ev * d
            while cur <= 0:
                if not m0 or usados == k:
                    return False
                b = m0.bit_length() - 1
                mb = m1[b]
                r = mb.bit_length() - 1
                v = (b << 5) | r
                take = cnt[v]
                rem = k - usados
                if take > rem:
                    take = rem
                need = (-cur) // v + 1
                if take > need:
                    take = need
                nc = cnt[v] - take
                cnt[v] = nc
                if not nc:
                    mb ^= BIT[r]
                    m1[b] = mb
                    if not mb:
                        m0 ^= BIT[b]
                cur += take * v
                usados += take
        return True

    def solve():
        while True:
            try:
                n = ni()
            except StopIteration:
                break
            k = ni()
            d = ni()

            if d == 0 or k == 0:
                for _ in range(n):
                    ni()
                out.append(1 if d == 0 else 1 + n * d)
                continue

            events = array("i")
            all_cnt = [0] * 1001
            gap = 0
            pref = 0
            min_pref = 0
            num_pos = 0

            for _ in range(n):
                x = ni()
                if x > 0:
                    if gap:
                        events.append(-gap)
                        gap = 0
                    events.append(x)
                    all_cnt[x] += 1
                    num_pos += 1
                    pref += x - d
                else:
                    gap += 1
                    pref -= d
                if pref < min_pref:
                    min_pref = pref

            if gap:
                events.append(-gap)

            if num_pos <= k:
                out.append(1 - min_pref)
                continue

            rem = k
            sum_top_k = 0
            vstar = 0
            take_vstar = 0
            for val in range(1000, 0, -1):
                c = all_cnt[val]
                if c:
                    if c >= rem:
                        sum_top_k += rem * val
                        vstar = val
                        take_vstar = rem
                        break
                    sum_top_k += c * val
                    rem -= c

            lo = 1 + n * d - sum_top_k
            min_bound = 1 - min_pref
            if min_bound > lo:
                lo = min_bound

            p = 0
            min_p = 0
            tv = take_vstar
            for ev in events:
                if ev > 0:
                    if ev > vstar:
                        p += ev
                    elif ev == vstar and tv:
                        p += ev
                        tv -= 1
                    p -= d
                else:
                    p += ev * d
                if p < min_p:
                    min_p = p
            hi = 1 - min_p

            while lo < hi:
                mid = (lo + hi) >> 1
                if check(mid, events, k, d):
                    hi = mid
                else:
                    lo = mid + 1

            out.append(lo)

        for i in out:
            print(i)

    # si hay un solo caso: solve()
    solve()

if __name__ == "__main__":
    main()