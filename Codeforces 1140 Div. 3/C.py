import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        n, x = read_ints()
        nums = read_ints()
        imp = True
        cad = "-"

        for i in range(1, n):
            if x == 1 or nums[i] == 1:
                if nums[i] >= nums[i-1]:
                    cad += "-"
                elif (nums[i]*x) >= nums[i-1]:
                    cad += "*"
                    nums[i] = nums[i]*x
                elif (nums[i] + x) >= nums[i-1]:
                    cad += "+"
                    nums[i] += x
                else:
                    res.append(-1)
                    imp = False
                    break
            else:
                if nums[i] >= nums[i-1]:
                    cad += "-"
                elif (nums[i] + x) >= nums[i-1]:
                    cad += "+"
                    nums[i] += x
                elif (nums[i]*x) >= nums[i-1]:
                    cad += "*"
                    nums[i] = nums[i]*x
                else:
                    res.append(-1)
                    imp = False
                    break
        if imp:
            res.append(cad)
    for i in res:
        print(i)
    pass

if __name__ == "__main__":
    solve()