def addBinary(a: str, b: str) -> str:
    s1 = int(a,2)
    s2 = int(b,2)
    sum = s1 + s2

    sum = bin(sum)

    return str(sum)[2:]

print(addBinary("11", "1"))
