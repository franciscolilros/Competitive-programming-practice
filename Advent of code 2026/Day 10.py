import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    inputs = []
    curr = []
    while True:
        line = read()
        if not line:
            if not curr:
                break
            inputs.append(curr)
            curr = []
        else:
            line = list(line)
            curr.append(line)

    for t in range(len(inputs)):
        curr = inputs[t]
        n = len(curr)
        m = len(curr[0])

        separadores = []
        for j in range(m):
            cont = 0
            for i in range(n):
                if curr[i][j] == "#":
                    cont += 1
            if cont == n:
                separadores.append(j)

        mapas = []
        for k in separadores:
            s = 0
            actual = []
            for i in range(n):
                actual.append(curr[i][s:k])
            mapas.append(actual)
            s = k
        
    
    for mapa in mapas:
        for i in mapa:
            print("".join(i))

if __name__ == "__main__":
    solve()