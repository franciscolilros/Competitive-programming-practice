import sys

def main():
    data = iter(sys.stdin.buffer.read().split())

    def ni():
        return int(next(data))

    def na(n):
        return [ni() for _ in range(n)]

    def ns():
        return next(data).decode()

    out = []

    def solve():
        n = ni()
        m = ni()

        a = na(n)
        b = na(m)

        a.sort(reverse=True)
        b.sort(reverse=True)

        prefA = [0] * (n + 1)
        prefB = [0] * (m + 1)

        for i in range(n):
            prefA[i + 1] = prefA[i] + a[i]

        for i in range(m):
            prefB[i + 1] = prefB[i] + b[i]

        res = float('-inf')

        k = min(n, m)

        for i in range(1, k + 1):

            res = max(
                res, 
                2 * (prefA[i] + prefB[i]) - min(a[i - 1], b[i - 1])
            )

            if i < n:
                res = max(
                    res, 
                    2 * (prefA[i + 1] + prefB[i]) - a[i]
                )

            if i < m:
                res = max(
                    res,
                    2 * (prefA[i] + prefB[i + 1]) - b[i]
                )

        out.append(res)
        


        # while b1 and b2:
        #     m1 = b1[-1]
        #     m2 = b2[-1]
        #     n1 = b1[0]
        #     n2 = b2[0]
        #     n = len(b1)
        #     m = len(b2)

        #     if n == m:
        #         if max(m1, -n1) >= max(m2, -n2):
        #             if abs(m1) >= abs(n1):
        #                 res += m1
        #                 b1 = [x - m1 for x in b1]
        #                 b2 = [x + m1 for x in b2]
        #                 b1.pop()
        #             else:
        #                 res += n1
        #                 b1 = [x - n1 for x in b1]
        #                 b2 = [x + n1 for x in b2]
        #                 b1.pop(0)
        #         else:
        #             if abs(m2) >= abs(n2):
        #                 res += m2
        #                 b2 = [x - m2 for x in b2]
        #                 b1 = [x + m2 for x in b1]
        #                 b2.pop()
        #             else:
        #                 res += n2
        #                 b2 = [x - n2 for x in b2]
        #                 b1 = [x + n2 for x in b1]
        #                 b2.pop(0)
        #     elif n > m:
        #         if -n1 >= m2:
        #             res += n1
        #             b1 = [x - n1 for x in b1]
        #             b2 = [x + n1 for x in b2]
        #             b1.pop(0)
        #         else:
        #             res += m2
        #             b2 = [x - m2 for x in b2]
        #             b1 = [x + m2 for x in b1]
        #             b2.pop()
        #     elif n < m:
        #         if m1 >= -n2:
        #             res += m1
        #             b1 = [x - m1 for x in b1]
        #             b2 = [x + m1 for x in b2]
        #             b1.pop()
        #         else:
        #             res += n2
        #             b2 = [x - n2 for x in b2]
        #             b1 = [x + n2 for x in b1]
        #             b2.pop(0)

        # if b1:
        #     res += b1[0]
        # else:
        #     res += b2[0]
        # out.append(res)

        # while b1 and b2:
        #     m1 = b1[-1]
        #     m2 = b2[-1]
        #     if m1 == m2:
        #         if n >= m:
        #             b1.pop()
        #             res += m1
        #             b1 = [x - m1 for x in b1]
        #             b2 = [x + m1 for x in b2]
        #         else:
        #             b2.pop()
        #             res += m2
        #             b2 = [x - m2 for x in b2]
        #             b1 = [x + m2 for x in b1]
        #     elif m1 > m2:
        #         b1.pop()
        #         res += m1
        #         b1 = [x - m1 for x in b1]
        #         b2 = [x + m1 for x in b2]
        #     else:
        #         b2.pop()
        #         res += m2
        #         b2 = [x - m2 for x in b2]
        #         b1 = [x + m2 for x in b1]
        # b1 = b1[::-1]
        # b2 = b2[::-1]
        # while b1:
        #     m1 = b1[-1]
        #     res += m1
        #     b1 = [x - m1 for x in b1]
        #     b1.pop()
        # while b2:
        #     m2 = b2[-1]
        #     res += m2
        #     b2 = [x - m2 for x in b2]
        #     b2.pop()
                    
        pass



    # si hay un solo caso: solve()
    for _ in range(ni()):  
        solve()

    print("\n".join(map(str, out)))

if __name__ == "__main__":
    main()