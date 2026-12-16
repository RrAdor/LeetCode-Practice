def decodeString(s: str):
    stack = []
    for i in s:
        if i != ']':
            stack.append(i)
        else:
            str = ''
            while stack[-1] != '[':
                str = stack.pop() + str

            stack.pop()
            n = ''
            while stack and stack[-1].isdigit():
                n = stack.pop() + n

            str = str * int(n)
            stack.append(str)

    return ''.join(stack)

print(decodeString("3[a]2[bc]")) 

