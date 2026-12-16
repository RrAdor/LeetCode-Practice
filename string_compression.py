def compress(chars):
    l = len(chars)
    i = 0
    count = 0
    while(i<l):
        gl = 1
        while(i+gl<l and chars[i]==chars[i+gl]):
            gl+=1
        chars[count] = chars[i]
        count+=1
        if(gl>1):
            sring = str(gl)
            chars[count:count+len(sring)] = list(sring)
            count+=len(sring)
        i += gl
    return count


chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
print(compress(chars))
