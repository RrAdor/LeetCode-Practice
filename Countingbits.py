
def countBits(n):
    x = []
    for i in range(n + 1):
        x.append(0)
        j = i
        while(i):
            if(i % 2 == 1):
                x[j] += 1 
                i //= 2
            else:
                i //= 2
    return x

print(countBits(5))

