def ct(str):
    uc=0
    lc=0
    for char in str:
        if(char.isupper()):
            uc=uc+1
        else:
            lc=lc+1

    print("UpperCase=",uc)
    print("LowerCase=",lc)

str=input("Enter any string=")
ct(str)
