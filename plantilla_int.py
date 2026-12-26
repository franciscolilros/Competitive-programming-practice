import sys

def readline():
    return sys.stdin.readline().strip()

def ni():
    x = int(readline())
    if x == -1:  # consulta inválida o límite superado: salir ya
        sys.exit()
    return x

def ask(*args):
    print("?", *args, flush=True)
    return ni()  # cámbialo si la respuesta no es un entero

def answer(*args):
    print("!", *args, flush=True)

def solve():
    n = int(readline())
    # res = ask(1, n)
    answer(n)

for _ in range(int(readline())):  # si hay un solo caso: solve()
    solve()