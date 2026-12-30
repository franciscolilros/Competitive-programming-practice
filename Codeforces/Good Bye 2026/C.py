import sys
from collections import Counter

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
        n, k = na(2)
        nums = na(n)

        counts = Counter(nums)
        if max(counts.values()) >= k:
            out.append(0)
            return

        fixed_mask = 0
        ans = 0

        for bit in range(19, -1, -1):
            candidate_mask = fixed_mask | (1 << bit)
            group_counts = {}
            ok = False

            for val, freq in counts.items():
                key = val & candidate_mask
                new_c = group_counts.get(key, 0) + freq
                if new_c >= k:
                    ok = True
                    break
                group_counts[key] = new_c

            if ok:
                fixed_mask = candidate_mask
            else:
                ans |= 1 << bit

        out.append(ans)



    # si hay un solo caso: solve()
    for _ in range(ni()):  
        solve()

    print("\n".join(map(str, out)))

if __name__ == "__main__":
    main()