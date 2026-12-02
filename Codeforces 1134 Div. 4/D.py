import sys
input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = []
    t = int(read())
    for _ in range(t):
        temp = set()
        length = int(read())
        word = read()
        l = 0
        r = length - 1
        while l <= r:
            if (ord(word[r]) - ord(word[l])) != 0:
                a = ord(word[r])
                b = ord(word[l])
                if a > b:
                    a, b = b, a
                for i in range(a, b):
                    temp.add(i)
            l += 1
            r -= 1

        res.append(len(temp))

    for i in res:
        print(i)

    pass

if __name__ == "__main__":
    solve()