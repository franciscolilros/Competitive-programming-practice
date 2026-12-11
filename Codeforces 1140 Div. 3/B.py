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
        s = 0
        tot = 0
        temp = [0] * len(nums)
        for i, a in enumerate(nums):
            temp[a-1] = i
        temp = temp[::-1]


        for i in temp:
            tot += abs(s - i)
            s = i
        
        res.append(tot)
    for i in res:
        print(i)
    pass

if __name__ == "__main__":
    solve()