sp=1
no=6
no2=4
for r in range(1,6):
    for c in range(1,sp):
        print('',end=" ")
    for c in range(1,no):
        print(c)
    for c in range(c,no2):
        print(c,end=" ")
sp=sp+1
no=no-1
no2=no2-1
print()
        
