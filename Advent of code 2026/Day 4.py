import sys

input = sys.stdin.readline

read = lambda:input().strip()
read_ints = lambda:list(map(int, read().split()))

def solve():
    res = 0
    lines = ""
    while True:
        line = read()
        if not line:
            break


        # length = 1
        # valid = False
        # while length <= len(line) and not valid:
        #     rep = [""] * length
        #     for i in range(len(line)):
        #         if line[i] == "?":
        #             if i == (len(line) - 1):
        #                 valid = True
        #                 break
        #         else:
        #             if rep[i%length] == "":
        #                 rep[i%length] = line[i]
        #             elif rep[i%length] != line[i]:
        #                 break
        #             if i == (len(line)-1):
        #                 valid = True
        #                 break
        #     if not valid:
        #         length += 1
        # res += length

        lines += line
    print(lines)


    line = lines
    length = 1
    valid = False
    while length <= len(line) and not valid:
        rep = [""] * length
        for i in range(len(line)):
            if line[i] == "?":
                if i == (len(line) - 1):
                    valid = True
                    break
            else:
                if rep[i%length] == "":
                    rep[i%length] = line[i]
                elif rep[i%length] != line[i]:
                    break
                if i == (len(line)-1):
                    valid = True
                    break
        if not valid:
            length += 1
    res += length

    print(res)
    pass

if __name__ == "__main__":
    solve()