def HashFunction(name,tele,N):
    return tele%N
def display(table):
    for i in range(len(table)):
        print(i,end=" ")

        for j in table[i]:
            print("-->",end=" ")
            print(j,end=" ")

        print()
def main():
    size=int(input("Enter the size of the database you want to store:"))
    print("_"*50)
    print()
    HashTable=[[] for _ in range(size)]
    for i in range(size):
        print("Enter the name of the:",i+1,"Person:",end=" ")
        Name=input()
        print()
        print("Enter the telephone number of the:",Name,":",end=" ")
        Telephone_No=int(input())
        print()
        address=HashFunction(Name,Telephone_No,size)
        Details="[Name: "+Name+" , "+"Tele_No:"+str(Telephone_No)+"]"
        HashTable[address].append(Details)
    print("_"*50)
    print()
    display(HashTable)
if __name__=='__main__':
    main()
    

    













        
