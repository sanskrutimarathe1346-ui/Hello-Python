#tuple1=(45,67,89,22,90,65,34,90,30,67,22,44)
#for digit in tuple1:
    #if((tuple1.count(digit))>1):
        #print(digit)
        

tpnum=('zero','one','two','three','four','five','six','seven','eight','nine')
str=" "
num=input("enter number=")
for ch in num:
    if(ch=='0'):
        str+=tpnum[0]+" "
    if(ch=='1'):
        str+=tpnum[1]+" "
    if(ch=='2'):
        str+=tpnum[2]+" "
    if(ch=='3'):
        str+=tpnum[3]+" "
    if(ch=='4'):
        str+=tpnum[4]+" "
    if(ch=='5'):
        str+=tpnum[5]+" "
    if(ch=='6'):
        str+=tpnum[6]+" "
    if(ch=='7'):
        str+=tpnum[7]+" "
    if(ch=='8'):
        str+=tpnum[8]+" "
    if(ch=='9'):
        str+=tpnum[9]+" "

print(str)
