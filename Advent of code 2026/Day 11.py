import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))
cont = 0
def solve():
    moves = []
    while True:
        line = read().split()
        line = line[2:]
        if not line:
            break
        moves.append(line)
    print(line)
    acc = 2026
    for i in range(len(moves)):
        acc = action(moves[i], acc)

    print(acc)
    print(cont)


def condition(line):
    if line[5] == ">":
        return True
    else:
        return False

def action(line, acc):
    global cont
    if len(line)>3:
        cont += 1
        if condition(line):
            if acc > int(line[-1]):
                acc = act(line, acc)
        else:
            if acc < int(line[-1]):
                acc = act(line, acc)
    else:
        acc = act(line, acc)
    return acc

def act(line, acc):
    if line[0] == "acc":
        if line[1] == "+":
            acc = acc + int(line[2])
        else:
            acc = acc - int(line[2])
    else:
        if line[1] == "+":
            acc = int(line[0]) + acc
        else:
            acc = int(line[0]) - acc
    return acc

        

if __name__ == "__main__":
    solve()