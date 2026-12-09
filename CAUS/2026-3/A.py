import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n = int(read())
        nums = read_ints()
        nums.sort()
        value = nums[1]-nums[0]
        for i in range(len(nums)-1):
            value = min(value, abs(nums[i+1]-nums[i]))
        res.append(value)

    for i in res:
        print(i)
    pass

if __name__ == "__main__":
    solve()