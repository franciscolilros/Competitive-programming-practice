import sys
# sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n = int(read())
        nums = read_ints()

        s = {0}
        suma = sum(nums)
        mitad = suma // 2
        for i in nums:
            s.update({j + i for j in s if j + i <= mitad})
            if mitad in s:
                break

        mejor = max(s)
        res.append(suma - 2*mejor)

    for i in res:
        print(i)
    pass

if __name__ == "__main__":
    solve()