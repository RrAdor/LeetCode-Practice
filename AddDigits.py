def addDigits(num: int) -> int:
    ans = 0
    while num:
        ans = ans + num%10
        num = num//10
    if ans < 10:
        return ans
    else:
        return addDigits(ans)



print(addDigits(38))
