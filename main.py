L = [4,5,1,2,9,7,10,8]
print("orignal list:",L)
count = 0
for i in L:
    count = count+ i

avg = count/len(L)
print("sum is :",count)
print("avg:" , avg)
L.sort()
print("The Smallest Element Is:", L[0])
print("The Biggest Element Is:", L[-1])