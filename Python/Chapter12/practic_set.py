try:
    with open ("1.txt", "r") as f:
        print(f.read())
except Exception as e:
    print(e)

try:
    with open ("2.txt", "r") as f:
        print(f.read())
except Exception as e:
    print(e)

try:
    with open ("3.txt", "r") as f:
        print(f.read())
except Exception as e:
    print(e)     
print("Thank You!")





print("------------------")

l= [1,2,3,4,5,6,7,8,9]
for i, item in enumerate (l):
    if i==2 or i==4 or i==6:
        print(item)



print("------------------")

n = 6
table = [n*i for i in range(1,11)]
print(table)



print("------------------")

try:
    a= 4 #int(input("Enter a: "))
    b= 0 #int(input("Enter b: "))
    print(a/b)
except ZeroDivisionError as e:
    print("Infinite")


print("------------------")

n = 6 #int(input("Enter the number"))
table = [n*i for i in range(1,11)]
with open ("table.txt","a") as f:
    f.write(f"Table of {n}: {str(table)}\n")
