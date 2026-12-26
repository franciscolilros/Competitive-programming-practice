import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n = int(read())
        nums = []
        max_x = 0
        max_y = 0
        for _ in range(n):
            a, b = read_ints()
            nums.append((a, b))
            if a > max_x: max_x = a
            if b > max_y: max_y = b

        cnt = [[0]*(max_y+1) for _ in range(max_x+1)]

        for x,y in nums:
            cnt[x][y] += 1


        for x in range(1, max_x + 1):
            row = cnt[x]
            prev_row = cnt[x-1]
            for y in range(1, max_y + 1):
                row[y] += max(prev_row[y], row[y-1])

        res.append(cnt[max_x][max_y])

    for i in res:
        print(i)


if __name__ == "__main__":
    solve()