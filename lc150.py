from math import ceil
from math import floor
import string

def evalRPN(tokens: list[str]) -> int:
    stk = []
    for i in tokens:
        if i in "+-*/":
            b, a = stk.pop(), stk.pop()
            if i == "+":
                stk.append(a+b)
            elif i == "-":
                stk.append(a-b)
            elif i == "*":
                stk.append(a*b)
            else:
                dev = a/b
                if dev < 0:
                    stk.append(ceil(a/b))
                else:
                    stk.append(floor(a/b))
        else:
            stk.append(int(i))
    return stk[0]

if __name__ == "__main__":
    tokens = input("input the list").split()
    print(evalRPN(tokens))