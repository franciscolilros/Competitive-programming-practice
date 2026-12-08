import os
import sys
sys.setrecursionlimit(10**6)

def solve():
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input_day7.txt")
    with open(ruta, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()

    known, moves, rules = {}, [], []
    for raw in lines:
        t = raw.split()
        if not t:
            continue
        if t[-2] == "at":
            x, y = map(int, t[-1].split(","))
            known[t[0]] = (x, y)
        elif t[-2] == "and":
            rules.append((t[0], t[-3], t[-1]))
        else:
            dx, dy = map(int, t[2].split(","))
            moves.append((t[0], t[-1], (dx, dy)))

    par, off, pos = {}, {}, {}

    def find(x):
        if x not in par:
            par[x] = x
            off[x] = (0, 0)
        x0, path = x, []
        while par[x] != x:
            path.append(x)
            x = par[x]
        root, acc = x, (0, 0)
        for n in reversed(path):
            acc = (acc[0] + off[n][0], acc[1] + off[n][1])
            off[n] = acc
            par[n] = root
        return root, (off[x0] if path else (0, 0))

    def union(a, b, d):                     # a = b + d
        ra, oa = find(a)
        rb, ob = find(b)
        if ra == rb:
            return False
        o = (ob[0] + d[0] - oa[0], ob[1] + d[1] - oa[1])   # ra = rb + o
        par[ra] = rb
        off[ra] = o
        if ra in pos and rb not in pos:
            pos[rb] = (pos[ra][0] - o[0], pos[ra][1] - o[1])
        return True

    def get(x):
        r, o = find(x)
        return (pos[r][0] + o[0], pos[r][1] + o[1]) if r in pos else None

    def setp(x, c):
        r, o = find(x)
        if r in pos:
            return False
        pos[r] = (c[0] - o[0], c[1] - o[1])
        return True

    for a, b, d in moves:
        union(a, b, d)
    for k, c in known.items():
        setp(k, c)

    changed = True
    while changed:
        changed = False
        # 1) calcular coordenadas
        for m, a, b in rules:
            M, A, B = get(m), get(a), get(b)
            if A and B and not M:
                changed |= setp(m, ((A[0] + B[0]) // 2, (A[1] + B[1]) // 2))
            elif M and A and not B:
                changed |= setp(b, (2 * M[0] - A[0], 2 * M[1] - A[1]))
            elif M and B and not A:
                changed |= setp(a, (2 * M[0] - B[0], 2 * M[1] - B[1]))
        # 2) mismos extremos (por clase) => medios relacionados
        seen = {}
        for m, a, b in rules:
            ra, oa = find(a)
            rb, ob = find(b)
            s = (oa[0] + ob[0], oa[1] + ob[1])
            if ra == rb:
                changed |= union(m, ra, (s[0] // 2, s[1] // 2))
                continue
            key = (ra, rb) if ra < rb else (rb, ra)
            if key in seen:
                m2, s2 = seen[key]
                dd = (s[0] - s2[0], s[1] - s2[1])
                if dd[0] % 2 or dd[1] % 2:
                    print("paridad impar", m, m2, file=sys.stderr)
                changed |= union(m, m2, (dd[0] // 2, dd[1] // 2))
            else:
                seen[key] = (m, s)
        # 3) mismo medio (por clase) + extremo común => los otros extremos se relacionan
        groups = {}
        for m, a, b in rules:
            r, o = find(m)
            groups.setdefault(r, []).append((o, a, b))
        for lst in groups.values():
            for i in range(len(lst)):
                for j in range(i + 1, len(lst)):
                    o1, a1, b1 = lst[i]
                    o2, a2, b2 = lst[j]
                    dm = (o1[0] - o2[0], o1[1] - o2[1])
                    for p1, q1 in ((a1, b1), (b1, a1)):
                        for p2, q2 in ((a2, b2), (b2, a2)):
                            rp1, op1 = find(p1)
                            rp2, op2 = find(p2)
                            if rp1 == rp2:
                                d = (op2[0] - op1[0] + 2 * dm[0], op2[1] - op1[1] + 2 * dm[1])
                                changed |= union(q1, q2, d)

    for n in ("SHOVEL", "X", "RDJ"):
        print(get(n))

if __name__ == "__main__":
    solve()