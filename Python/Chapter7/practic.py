# num = int(input("Enter the number: "))

# for i in range (1,11):
#     print (f"{num} * {i} = {num*i}")


# print("------------------")
# l = ["Harry", "Subham", "Sumit", "Swati", "Rahul"]
# for name in l:
#     if (name.startswith("S")):
#         print(f"Hellow {name}")


# print("------------------")
# num = int(input("Enter the number: "))
# i=1
# while i<11:
#     print (f"{num} * {i} = {num*i}")
#     i+=1


# print("------------------")
# num = int(input("Enter the number range: "))

# for i in range(2, num):
#     if (num%i)==0:
#         print(f"{num} is composit number")
#         break
# else:
#     print(f"{num} is prime number")




# print("------------------")
# i=0
# sum = 0
# n = int(input("Enter the number "))
# while i<=n :
#     sum +=i
#     i+=1
# print(sum)



# print("------------------")
# i=0
# prod = 1
# n = int(input("Enter the number "))
# for i in range(1,n+1):
#     prod *=i
# print(prod)



# print("------------------")
# '''
#   *
#  ***
# *****
# '''
# n = int(input("Enter the number "))
# for i in range(1,n+1):
#     print(" " * (n-i), end="")
#     print("*" * (2*i-1),end="")
#     print("")




# print("------------------")
# '''
# *
# ***
# *****
# '''
# n = int(input("Enter the number "))
# for i in range(1,n+1):
#     print("*" * (2*i-1),end="")
#     print("")



# print("------------------")
# '''
# * * *
# *   *
# * * *
# '''
# n = int(input("Enter the number "))
# for i in range(1,n+1):
#     if(i==1 or i==n):
#         print(" * "* n,end="")
#     else:
#         print(" * ",end="")
#         print("   " *(n-2),end="")
#         print(" * ",end=""),
#     print("")




# print("------------------")
n = int(input("Enter the number "))
for i in range(1,11):
    print(f"{n} * {11-i} = {n*(11-i)}")