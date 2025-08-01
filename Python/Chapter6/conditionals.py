a = int(input("Enter the age: "))

# if elif else ladder

if(a>=18):
    print("You are above the age of consent") # the whitesapce at the begning is known as indentation
    print("Good for you")

elif(a<=0):
    print("You are entering invalid age")

else:
    print("You are below the age of consent")
    print("Bad for you")

# Importanat Notes:-
#1. There can be any no of elif statements
#2. else statement executed only when if and all elif condition is failed