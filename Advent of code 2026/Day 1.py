import sys
from collections import *

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

# def solve():
#     lines = defaultdict(int)
#     maxs = [(0, 0)] * 10
#     while True:
#         try:
#             line = read()
#             if not line:
#                 break
#             line = int(line)
#         except EOFError:
#             break

#         lines[line] += 1

#         for i in range(len(maxs)):
#             if maxs[i][0] < lines[line]:
#                 maxs[i] = (lines[line], line)
#                 maxs.sort()
#                 break
#
#        
#    print(maxs)


def solve():
    lines = defaultdict(int)
    mins = [(0, 10)] * 3
    while True:
        try:
            line = read()
            if not line:
                break
            line = int(line)
        except EOFError:
            break

        lines[line] += 1

    for i in lines.items():
        for j in range(len(mins) - 1, -1, -1):
            if i[1] < mins[j][1]:
                mins[j] = (i[0], i[1])
                mins.sort(key=lambda x:x[1])
                break

    print(mins)

if __name__ == "__main__":
    solve()