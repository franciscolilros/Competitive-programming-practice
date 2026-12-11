import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    tot = []
    for _ in range(t):
        n = int(read())
        cadena = read()
        dicc = {"U":0,"D":0,"R":1,"L":1}

        dir = dicc[cadena[0]]
        last = cadena[0]
        res = 0
        cont = 1
        for i in cadena[1:]:
            if dir != dicc[i]:
                cont = 1
            else:
                if last != i:
                    res += cont
                cont += 1
            dir = dicc[i]
            last = i
        tot.append(res)
    for i in tot:
        print(i)
    pass

if __name__ == "__main__":
    solve()