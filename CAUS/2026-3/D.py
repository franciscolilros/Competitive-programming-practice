import sys
from bisect import bisect_left

def tokens():
    for line in sys.stdin.buffer:
        yield from line.split()

def main():
    it = tokens()
    n = int(next(it)); m = int(next(it))
    pl = []
    for _ in range(n):
        x = int(next(it)); y = int(next(it)); r = next(it) == b'1'
        pl.append(((x << 64) // y, y, x, r))
    pl.sort()

    left = []; rebels = []
    i = 0
    while i < n:
        key = pl[i][0]; j = i; lst = []
        while j < n and pl[j][0] == key:
            if pl[j][3]:
                lst.append((pl[j][2], pl[j][1]))
            j += 1
        left.append(i); rebels.append(lst); i = j

    g = len(left)
    nxt = list(range(g + 1))
    for k in range(g):
        if not rebels[k]:
            nxt[k] = k + 1

    def find(k):
        root = k
        while nxt[root] != root:
            root = nxt[root]
        while nxt[k] != root:
            nxt[k], k = root, nxt[k]
        return root

    out = []
    for _ in range(m):
        p = int(next(it))
        k = find(bisect_left(left, p))
        if k >= g:
            out.append("0 0")
        else:
            x, y = rebels[k].pop()
            if not rebels[k]:
                nxt[k] = k + 1
            out.append(f"{x} {y}")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))

main()