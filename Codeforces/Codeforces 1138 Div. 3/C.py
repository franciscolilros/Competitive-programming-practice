#https://codeforces.com/contest/2292/problem/C

import sys

input = sys.stdin.readline

def solve():
    line = input().strip()
    if not line:
        return
    t = int(line)
    out = []
    for _ in range(t):
        n = int(input().strip())
        s = input().strip()
        if n % 2 == 0 and any(s[i] == s[i - 1] for i in range(1, n)):
            out.append("YES")
        else:
            out.append("NO")
    print("\n".join(out))

if __name__ == "__main__":
    solve()