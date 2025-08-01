# num1 = input("Enter 1st num: ")
# num2 = input("Enter 2nd num: ")
# num3 = input("Enter 3rd num: ")
# num4 = input("Enter 4th num: ")

# if(num1>num2 and num1>num3 and num1>num4):
#     print(f"{num1} is greater")
# elif(num2>num1 and num2>num3 and num2>num4):
#     print(f"{num2} is greater")
# elif(num3>num2 and num3>num1 and num3>num4):
#     print(f"{num3} is greater")
# elif(num4>num2 and num4>num3 and num4>num1):
#     print(f"{num4} is greater")




# marks1 = int(input("Enter Marks 1: "))
# marks2 = int(input("Enter Marks 2: "))
# marks3 = int(input("Enter Marks 3: "))

# total_percentage = (100*(marks1 + marks2 + marks3))/300
# if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
#     print("you are pass", total_percentage)
# else:
#     print("You are fail. Try again next year", total_percentage)



# p1 = "Make a lot of money"
# p2 = "buy now" 
# p3 = "subscribe this"
# p4 = "click this"

# message = input("Enter your comment: ")
# if(p1 in message or p2 in message or p3 in message or p4 in message):
#     print("This comment is spam")
# else:
#     print("This comment is not spam")



# username = input("Enter username: ")

# if(len(username)<10):
#     print("Your username is less then 10 character")
# else:
#     print("All is well!")




# l = ["Harry", "Rohan", "Subham", "Divya"]

# name = input("Enter youe name: ")

# if (name in l):
#     print("Your name is in the list")
# else:
#     print("Your name is not in the list")




# marks = int(input( "Enter your marks: "))
# if(marks<=100 and marks>=90):
#     grade = "Ex"
# elif(marks<90 and marks>=80):
#     grade = "A"
# elif(marks<80 and marks>=70):
#     grade = "B"
# elif(marks<70 and marks>=60):
#     grade = "C"
# elif(marks<60 and marks>50):
#     grade = "D"
# elif(marks<50 ):
#     grade = "F"
# print(f"Your grade id {grade}")




post = input("Enter the post: ")

if("Harry".lower() in post.lower()):
    print("This post is talking about harry")
else:
    print("This post is not talking about harry")
