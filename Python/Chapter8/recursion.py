# recursion is a function which calls itself
'''
factorial (0) = 1
factorial (1) = 1
factorial (2) = 2x1
factorial (3) = 3x2x1
factorial (4) = 4x3x2x1
factorial (5) = 5x4x3x2x1
factorial (n) = nx(n-1)......3x2x1
factorial (n) = nxfactorial(n-1)

'''

# def factorial(n):
#     if(n==1 or n==0):
#         return 1
#     return n * factorial(n-1)
# n = (int(input("Enter the number: ")))
# print(f"The factorial of {n} is {factorial(n)}")




#print("------------------")
'''
sum(n) = 1+2+3+.....n
sum(n) = sum(n-1)+n
'''

# def sum(num):
#     if(num==1):
#         return 1
#     return sum(num-1) + num

# num= int(input("Enter the number: "))
# print(sum(num))





'''
***
**
*
'''
print("------------------")
def star(num):
    if(num==0):
        return
    print("*"*num)
    star(num-1)

star(3)


