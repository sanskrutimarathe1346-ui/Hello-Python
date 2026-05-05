st=2
sp=3
for i in range(1,4):
    print()
    for j in range(1,sp):
        print(' ',end=' ')
    for j in range(1,st):
        print('*',end=' ')
    st=st+2
    sp=sp-1
st=st-4
sp=2
for i in range(1,3):
    print()
    for j in range(1,sp):
        print(' ',end=' ')
    for j in range(1,st):
        print('*',end=' ')
    st=st-2
    sp=sp+1
