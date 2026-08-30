def mw(words):
    ctr = 0
    lst =[]
    for word in words:
        if len(word)> 1 and word[0] == word[-1]:
            ctr = ctr+1
            lst.append(word)
    print("list of all letters with 1st word bieng same word as lat word is:", lst)
    return ctr
count = mw(['abc', 'cfc','xyz','aba','1221'] )
print("list of all letters with 1st word bieng same word as lat word is:", count)
