# def goodDay(name, ending):
#     print("Good Day, " + name)
#     print(ending)

# goodDay("Harry", "Thanks")
# goodDay("Divya", "Thank You")


# print("-------------------")
# def avg():
#     a = int(input("Enter the number: "))
#     b = int(input("Enter the number: "))
#     c = int(input("Enter the number: "))
#     average = (a+b+c)/3
#     print(average)
#     return(average)

# a = avg()
# print (a)



# print("-------------------")
# # Default value
# def goodDay(name, ending = "Thank You"):
#     print("Good Day, " + name)
#     print(ending)

# goodDay("Harry", "Thanks")
# goodDay("Divya")





# print("-------------------")
# def graterNo(n1,n2,n3):
#     if(n1>n2 and n1>n3):
#         return n1
#     elif(n2>n1 and n2>n3):
#         return n2
#     else:
#         return n3
    
# a = int(input("Enter the 1st number: "))
# b = int(input("Enter the 2nd number: "))
# c = int(input("Enter the 3rd number: "))
# print (f"Greater number is :{graterNo(a,b,c)}")



# print("-------------------")
# def inc_to_cen(num):
#     return num*2.54

# num = int(input("Enter the number in inches: "))
# print(f"the corresponding value in cms is: {inc_to_cen(num)}")




# print("-----------------")
# def rem(l, word):
#     n = []
#     for item in l:
#         if not(item == word):
#             n.append(item.replace(word,""))      
#     return n

# l= ["Harry", "Sweta", "Divya", "Subham", "Rohan", "an"]
# print(rem(l, "an"))





print("-----------------")

def multiply(n):
    for i in range(1,11):
        print(f"{i} X {n} = {n*i}")

multiply(5)