st=8
sp=1
for i in range(1,5):
    print()
    for j in range(1,sp):
        print(" ",end=" ")
    for j in range(1,st):
        print(j%2,end=" ")
    st=st-2
    sp=sp+1
