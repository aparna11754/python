# function is a group of statement performing a apecific task
# when a program gets bigger in size and its complexity grows. it get s diffecult for a programer to keep track on which piece of code is doing what!
# def is the function definition
def avg():
    a = int(input("Enter the number: "))
    b = int(input("Enter the number: "))
    c = int(input("Enter the number: "))
    average = (a+b+c)/3
    print(average)

avg()

def goodDay():
    print("Good Day")
goodDay()

# Type of Functon
#1. Build in Function (already present in python)
#    eg. len(), print(), range()
#2. User Define Function (Defined by the user)
#    eg. goodDay(), avg()




print("----------------")
def greatest(num1, num2, num3):
    if(num1>num2 and num1 >num3):
        return (f"Greatest number is {num1}")
    elif(num2>num1 and num2 >num3):
        return (f"Greatest number is {num2}")
    else:
        return (f"Greatest number is {num3}")

num1 = int(input("Enter the 1st number"))
num2 = int(input("Enter the 2nd number"))
num3 = int(input("Enter the 3rd number"))
print(greatest(num1,num2,num3))




print("-----------------")
def f_to_c(temp):
    return (5*(temp-32))/9

temp= int(input("Enter the temperature in F: "))

print(round(f_to_c(temp),2))