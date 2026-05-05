marks=[]
i=0
while(i<5):
    submarks=int(input("Enter marks="))
    marks.append(submarks)
    i+=1

avg=sum(marks)/5

if(avg<40):
    print("Grade D")
elif(avg<60):
    print("Grade C")
elif(avg<80):
    print("Grade B")
else:
    print("Grade A")






    
