#sum of 3
l=[3,5,1,2,0,0,1,3,4,0]
r=[]
k=3
for i in range(len(l)-k+1):
    s=0
    for j in range(i,i+k):
        s+=l[j]
    r.append(s)
print(r)
#another approach optimized
l=[2,1,4,3,0,0,1,2,3]
k=4
s=0
r=[]
for i in range(k):
    s+=l[i]
r.append(s)
for i in range(k,len(l)):
    s+=l[i]-l[i-k]
    r.append(s)
print(r)
#maximum sum
l=[2,1,4,3,0,0,1,2,3,5]
k=4
s=0
for i in range(k):
    s+=l[i]
max=s
for i in range(k,len(l)):
    s+=l[i]-l[i-k]
    if max<s:
        max=s
print(max)
#minimum sum
l=[2,1,4,3,0,0,1,2,3,5]
k=4
s=0
for i in range(k):
    s+=l[i]
min=s
for i in range(k,len(l)):
    s+=l[i]-l[i-k]
    if min>s:
        min=s
print(min)
#maximum product
l=[2,1,4,3,0,0,1,2,3,5]
k=4
s=1
for i in range(k):
    s*=l[i]
    break
max=s
for i in range(k,len(l)):
    if l[i-k]==0:
        s=1
        for j in range(i-k+1,i+1):
            s*=l[j]
    else:
        s=(s//l[i-k])*l[i]
    if max<s:
        max=s
print(max)
#first negative index
l=[3,-1,-2,12,-3,0,4,1,-1,2,-3,4]
k=3
r=[]
for i in range(len(l)-k+1):
    for j in range(i,i+k):
        if l[j]<0:
            r.append(l[j])
            break
    else:
        r.append(0)
print(r)
#another approach
l=[3,-1,-2,12,-3,0,4,1,-1,2,-3,4]
k=3
r=[]
t=[]
i=0
j=0
while j<len(l):

    if l[j]<0:
        t.append(l[j])
    if j-i+1==k:
        if t:
            x=t[0]
            r.append(x)
        else:
            r.append(0)
        if t and l[i]==t[0]:
            t.pop(0)
        i+=1
    
    j+=1
    
print(r)
#anagrams
s='abcaacbaaccba'
c=0
t='abca'

for i in range(len(s)-len(t)+1):
    d={}
    f=0
    for v in t:
        if v in d:
            d[v]+=1
        else:
            d[v]=1
    
    for j in range(i,i+len(t)):
        d[s[j]]-=1
        
    for k in d.values():
        if k>0 or k<0:
            f=100
    if f==0:
        c+=1
print(c)
#another approach
s='abcaacbaaccba'
t='abca'
d={}
for v in t:
    if v in d:
        d[v]+=1
    else:
        d[v]=1  
c=0
i=0
j=0
while j<len(s):
    if s[j] in d:
        d[s[j]]-=1            

    if j-i+1==4:          
        f=0
        for val in d.values():  
            if val!=0:        
                f=100
        if f==0:
            c+=1
        if s[i] in d:
            d[s[i]]+=1        
        i+=1
    j+=1
print(c)  