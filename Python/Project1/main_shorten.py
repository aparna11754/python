import random

computer = random.choice([1,-1,0])
youstr = input("Enter your choice: ")
youdict={"s": 1, "w": -1, "g": 0}
reversedict= {1: "snake", -1: "water", 0:"gun"}
you = youdict[youstr]
print(f"You choose {reversedict[you]}\nComputer choose {reversedict[computer]}")
if (computer == you):
    print("Its Draw")
else:
    if((computer-you)==-1 or (computer-you)== 2):
        print("You win!")
    else:
        print("You loose!")