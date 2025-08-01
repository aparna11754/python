import random
'''
1 is for snake
-1 is for water
0 is for gun
'''

computer = random.choice([1,-1,0])
youstr = input("Enter your choice: ")
youdict={"s": 1, "w": -1, "g": 0}
reversedict= {1: "snake", -1: "water", 0:"gun"}
you = youdict[youstr]
print(f"You choose {reversedict[you]}\nComputer choose {reversedict[computer]}")
if (computer == you):
    print("Its Draw")
else:
    if (computer==-1 and you==1):
        print("You win!")
    elif(computer==-1 and you==0):
        print("You loose!")
    elif (computer==1 and you==0):
        print("You win!")
    elif(computer==1 and you==-1):
        print("You loose!")
    elif (computer==0 and you==-1):
        print("You win!")
    elif(computer==0 and you==1):
        print("You loose!")
    else:
        print("Something went wrong")