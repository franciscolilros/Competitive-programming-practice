import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = []
    t = int(read())
    for _ in range(t):
        nums = read_ints()

        nums.sort()
        if (nums[0] + 1) == nums[1] and nums[1] == (nums[2] -1):
            res.append("YES")
        else:
            res.append("NO")

    for i in res:
        print(i)

if __name__ == "__main__":
    solve()