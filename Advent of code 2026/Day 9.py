import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

dirs = {"|":(0,1,0,1), "-":(1,0,1,0), "J":(1,1,0,0), "L":(0,1,1,0), "7":(1,0,0,1), "F":(0,0,1,1),"#":(0,0,0,0),".":(1,1,1,1)}
tubes = {(0, 1, 0, 1): '|', (1, 0, 1, 0): '-', (1, 1, 0, 0): 'J', (0, 1, 1, 0): 'L', (1, 0, 0, 1): '7', (0, 0, 1, 1): 'F'}
values = {"|":2,"-":3,"F":5,"7":7,"L":11,"J":13,"#":0,".":0}
dn = (0, -1, 0, 1)
dm = (-1, 0, 1, 0)
inverses = {0:2,1:3,2:0,3:1}

def solve():
    input = []
    while True:
        line = read()
        if not line:
            break
        line = list(line)
        input.append(line)
    n = len(input)
    m = len(input[-1])

    change = True
    while change == True:
        change = False
        for i in range(n):
            for j in range(m):
                if check(input, i, j, n, m):
                    change = True
                # if input[i][j] != ".":
                #     pass
                # else:
                #     shape = []
                #     comp = []
                #     for t in range(4):
                #         if i+dn[t] >= 0 and j+dm[t] >= 0 and i+dn[t]<n and j+dm[t]<m:
                #             side = dirs[input[i+dn[t]][j+dm[t]]] 
                #             if side[inverses[t]] == 1:
                #                 shape.append(1)
                #                 if input[i+dn[t]][j+dm[t]] != ".":
                #                     comp.append(1)
                #                 else:
                #                     comp.append(0)
                #             else:
                #                 shape.append(0)
                #                 comp.append(0)
                #         else:
                #             comp.append(0)
                #             shape.append(0)
                #     if sum(shape) == 2:
                #         shape = tuple(shape)
                #         input[i][j] = tubes[shape]
                #         change = True
                #     elif sum(comp) == 2:
                #         comp = tuple(comp)
                #         input[i][j] = tubes[comp]
                #         change = True
    
    visitados = set()
    nuevos = set()
    stop = False
    for i in range(n):
        if stop:
            break
        for j in range(m):
            if stop:
                break
            shape, comp = construct(input, i, j, n, m)
            if sum(comp) == 1 and sum(shape) >= 2:
                v = (i,j)
                stop = True
                break

    print(v)
            

    for i in range(n):
        print("".join(input[i]))

    res = 0
    for i in range(n):
        for j in range(m):
            res += values[input[i][j]]*(1 + i + j*1000)
    print(res)



#Check for DFS
def construct(input, i, j, n, m):
    change = False
    shape = []
    comp = []
    if input[i][j] != ".":
        pass
    else:
        for t in range(4):
            if i+dn[t] >= 0 and j+dm[t] >= 0 and i+dn[t]<n and j+dm[t]<m:
                side = dirs[input[i+dn[t]][j+dm[t]]] 
                if side[inverses[t]] == 1:
                    shape.append(1)
                    if input[i+dn[t]][j+dm[t]] != ".":
                        comp.append(1)
                    else:
                        comp.append(0)
                else:
                    shape.append(0)
                    comp.append(0)
            else:
                comp.append(0)
                shape.append(0)
    return [shape, comp]




#Check for initial loop
def check(input, i, j, n, m):
    change = False
    if input[i][j] != ".":
        pass
    else:
        shape = []
        comp = []
        for t in range(4):
            if i+dn[t] >= 0 and j+dm[t] >= 0 and i+dn[t]<n and j+dm[t]<m:
                side = dirs[input[i+dn[t]][j+dm[t]]] 
                if side[inverses[t]] == 1:
                    shape.append(1)
                    if input[i+dn[t]][j+dm[t]] != ".":
                        comp.append(1)
                    else:
                        comp.append(0)
                else:
                    shape.append(0)
                    comp.append(0)
            else:
                comp.append(0)
                shape.append(0)
        if sum(shape) == 2:
            shape = tuple(shape)
            input[i][j] = tubes[shape]
            change = True
        elif sum(comp) == 2:
            comp = tuple(comp)
            input[i][j] = tubes[comp]
            change = True
    return change




if __name__ == "__main__":
    solve()