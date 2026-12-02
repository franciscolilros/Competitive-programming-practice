def myAtoi(self, s: str) -> int:
    res = 0
    temp = s.strip()
    if temp[0] == "-":
        sig = False
        temp = temp[1:]
    elif temp[0] == "+":
        sig = True
        temp = temp[1:]
    else:
        sig = True


    numeros = [i for i in range(0,10)]
    for i in temp:
        a = int(i)
        if a in numeros:
            res *= 10
            res += a
        else:
            break
    
    if not sig:
        res = -res
    
    if res < -2**31:
        return 2**31
    elif res > 2**31-1:
        return 2**31-1
    return res

print(myAtoi("","42"))