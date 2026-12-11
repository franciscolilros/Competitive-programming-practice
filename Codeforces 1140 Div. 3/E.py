import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    for _ in range(t):
        n = int(read())
        nums = []
        for _ in range(n):
            a, b = read_ints()
            nums.append((a, b))
        nums.sort()
        #DP (Me dí cuenta)
        for i in range(n):
            pass


    pass

if __name__ == "__main__":
    solve()