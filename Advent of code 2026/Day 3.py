import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    texto = []
    puntos = set()
    res = 0
    cont = 0
    while True:
        t = read()
        if not t:
            break
        texto.append(t)
        for i in range(len(t)):
            if t[i] == "#":
                puntos.add((cont, i))
        cont += 1
        

    # for i in range(len(texto)):
    #     for j in range(len(texto[i])):
    #         if texto[i][j] == "#":
    #             for k in range(1, min(len(texto)-i, len(texto[i])-j)):
    #                 if texto[i + k][j] == "#" and texto[i][j+k] == "#" and texto[i + k][j + k] == "#":
    #                     res += 1
    # print(res)
    
    lista_puntos = list(puntos)
    for idx1 in range(len(lista_puntos)):
        r1, c1 = lista_puntos[idx1]
        for idx2 in range(len(lista_puntos)):
            if idx1 == idx2:
                continue
            r2, c2 = lista_puntos[idx2]
            
            dr = r2 - r1
            dc = c2 - c1
            
            c = (r2 - dc, c2 + dr)
            d = (r1 - dc, c1 + dr)
            
            if c in puntos and d in puntos:
                res += 1

    print(res//4)
    
    
    pass

if __name__ == "__main__":
    solve()