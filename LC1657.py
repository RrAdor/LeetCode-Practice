def closeStrings(word1: str, word2: str) -> bool:
    freq1 = [0]*26
    freq2 = [0]*26

    for i in word1:
        freq1[ord(i)-ord('a')] += 1

    for i in word2:
        freq2[ord(i)-ord('a')] += 1

    for i in range(26):
        if(freq1[i]!=0 and freq2[i]==0) or (freq1[i]==0 and freq2[i]!=0):
            return False

    freq1.sort()
    freq2.sort()

    for i in range(26):
        if freq1[i] != freq2[i]:
            return False

    return True

if __name__ == "__main__":
    word1 = input("1st word: ")
    word2 = input("2nd word: ")
    # print("Word1: " + word1 + " Word2: " + word2)

    print(closeStrings(word1, word2))    
