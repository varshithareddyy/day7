s='reallazy'
st=[]
v=''
for i in s:
    if st and st[-1]==i:
        st.pop()
    else:
        st.append(i)
for i in st:
    v+=i
print(v)