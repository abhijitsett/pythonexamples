
num=[1,2,3,4,5,15,21,10,18]

print([n*n for n in num])

print([n*n for n in num if n%2 == 0])

print([n*n for n in num if n%2 == 0 if n%3 == 0])


print([n*n if n%2 == 0 else n*n*n for n in num])


lst=[]
for i in range(3,6):
    for j in range(5,7):
        lst.append(i*j)

print(lst)


print([i*j for i in range(3,6) for j in range(5,7)])


    
