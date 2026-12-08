import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = 0
    curr = 50
    temp = False
    while True:
        line = read()
        if not line:
            break
        direction = line[0]
        num = int(line[1:])
        # if direction == "L":
        #     curr = (curr - num) % 100
        # else:
        #     curr = (curr + num) % 100
        # if curr == 0:
        #     res += 1
        test = 55
        print(abs(test - 55)//100)
        if direction == "L":
            if curr - num <= 0:
                if curr == 0:
                    res -= 1
                res += abs((curr - num) // 100)
            curr = (curr - num) % 100
            if curr == 0:
                res += 1
        else:
            res += (curr + num)//100
            curr = (curr + num) % 100
        print(res)
    print(res)
    print(temp)
    pass

if __name__ == "__main__":
    solve()