def remove_stars(s: str):
    result = []
    for c in s:
        if c == '*':
            result.pop() if result else None
        else:
            result.append(c)
    return ''.join(result)

print(remove_stars("leet**cod*e"))