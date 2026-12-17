l=[5,6,7,2,16,9,1,8]
for i in range(1,len(l)):
    t=l[i]
    q=i
    for j in range(i-1,-1,-1):
        if l[j]>t:
            q=j
        else:
            break
    for k in range(i,q,-1):
        l[k]=l[k-1]
    l[q]=t
print(l)
