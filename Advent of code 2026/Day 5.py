import sys
import math
from collections import deque
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    actions = set(read().split())
    actions = list(actions)

    # res = set()
    # print(actions)
    # for i in actions:
    #     for j in actions:
    #         for k in actions:
    #             print(i, j, k)
    #             temp = action(["0"], i)
    #             temp = action(temp, j)
    #             temp = action(temp, k)
    #             num = 0
    #             for t in temp:
    #                 num *= 10
    #                 num += int(t)
    #             res.add(num)
    #
    # print(sum(res))

    visited = {'0'}
    queue = ['0']
    idx = 0

    while idx < len(queue):
        curr = queue[idx]
        idx += 1
        for a in actions:
            nxt = action(list(curr), a)
            nxt_str = str(int("".join(nxt)))
            if len(nxt_str) <= 4 and nxt_str not in visited:
                visited.add(nxt_str)
                queue.append(nxt_str)

    print(sum(int(x) for x in visited))



# def action(value, a):
#     b = a[1:-1]
#     if b == "bksp":
#         if len(value) == 1:
#             value = ["0"]
#         else:
#             value.pop()
#     elif b == "oct":
#         num = int("".join(value))
#         value = list(format(num, 'o'))
#     elif "->" in b:
#         value = [b[-1] if d == b[0] else d for d in value]
#     elif b[0] == "/":
#         num = 0
#         for i in value:
#             num *= 10
#             num += int(i)
#         print(num)
#         num = num//int(b[1:])
#         value = [i for i in str(num)]
#     elif b[0] == "*":
#         num = 0
#         for i in value:
#             num *= 10
#             num += int(i)
#         num = num*int(b[1:])
#         value = [i for i in str(num)]
#     else:
#         if value == ['0']:
#             value = [b]
#         else:
#             value.append(b)
#     return value

def action(value, a):
    b = a[1:-1]
    if b == "bksp":
        if len(value) == 1:
            value = ["0"]
        else:
            value.pop()
    elif b == "oct":
        num = int("".join(value))
        value = list(format(num, 'o'))
    elif "->" in b:
        value = [b[-1] if d == b[0] else d for d in value]
    elif b[0] == "/":
        num = 0
        for i in value:
            num *= 10
            num += int(i)
        print(num)
        num = num//int(b[1:])
        value = [i for i in str(num)]
    elif b[0] == "*":
        num = 0
        for i in value:
            num *= 10
            num += int(i)
        num = num*int(b[1:])
        value = [i for i in str(num)]
    else:
        if value == ['0']:
            value = [b]
        else:
            value.append(b)
    return value



if __name__ == "__main__":
    solve()