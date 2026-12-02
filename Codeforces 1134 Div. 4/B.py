import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        length = read()
        letter = read()
        cont = 0
        r = 0
        b = 1

        for i in range(0, len(letter)):
            if letter[i] == "R":
                if r == 1:
                    cont += 1
                else:
                    r = 1
                    b = 0
            elif letter[i] == "B":
                if b == 1:
                    cont += 1
                else:
                    b = 1
                    r = 0
        res.append(cont)

    for i in res:
        print(i)


if __name__ == "__main__":
    solve()