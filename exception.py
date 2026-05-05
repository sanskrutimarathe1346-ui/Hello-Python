"""x=int(input('Enter num1='))
y=int(input('Enter num2='))
try:
    result=x/y
except ZeroDivisionError:
    print('division by zero is not allowed')
else:
    print('Result=',result)
finally:
    print("Executed finally clause")"""

pswd = "1234567"

class WrongPassword(Exception):
    pass

try:
    p = input("Enter password=")
    if p != pswd:
        raise WrongPassword
    else:
        print("Password accepted")
except WrongPassword:
    print("Invalid Password")
