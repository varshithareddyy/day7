l=[5,4,9,14,2,3,6,4]
for i in range(len(l)-1,-1,-1):
    f=0
    for j in range(len(l)-1):
        f=100
        if l[j]>l[j+1]:
            l[j],l[j+1]=l[j+1],l[j]
    if f==0:
        break

print(l)