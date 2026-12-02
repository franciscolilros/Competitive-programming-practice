import sys
from collections import defaultdict, deque
input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    t = int(read())
    res = []
    for _ in range(t):
        length = int(read())
        nums = read_ints()
        temp = 0
        resList = deque()
        dicc = defaultdict(int)
        for i in nums:
            dicc[i] += 1

        sortedList = sorted(list(dicc.keys()))
        sortedList.reverse()
        resList.append(sortedList[0])
        temp += 1
        if dicc[sortedList[0]] > 1:
            for j in range(dicc[sortedList[0]]-1):
                resList.append(sortedList[0])
            temp += 1
        for i in sortedList:
           if i != sortedList[0]:
               if dicc[i] > 1:
                   for j in range(dicc[i]-1):
                       resList.append(i)
                   temp += 1
               resList.appendleft(i)
               temp += 1
        res.append((temp, resList))


    for i in res:
        print(i[0])
        print(*i[1])
    pass

if __name__ == "__main__":
    solve()