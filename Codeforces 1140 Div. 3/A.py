import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = []
    t = int(read())
    for _ in range(t):
        n = int(read())
        nums = read_ints()
        nums.sort()
        change = True
        for i in nums:
            if i%3==1 or i%3==0:
                res.append(i)
                change = False
                break
        if change:
            res.append(-1)
    for i in res:
        print(i)

if __name__ == "__main__":
    solve()