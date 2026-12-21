import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = []
    t = int(read())
    dicc = {}
    dicc[1] = 1
    dicc[2] = 2
    for i in range(3, 21):
        dicc[i] = dicc[i-1] + dicc[i-2]

    for _ in range(t):
        n = int(read())

        res.append(dicc[n])
    for i in res:
        print(i)
    pass

if __name__ == "__main__":
    solve()