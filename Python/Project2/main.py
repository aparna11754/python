# We are going to WAP that generate a random number and ask the user to guess it
# If the user guess it higher then the actual number, the programer display "Lower Number Please"
# Similarly, the user's guess is too low, the programer print "Higher Number Please"
# When the user guesses the correct number, the program display the number of guesses the player used to arrive at he number
import random

n = random.randint(1,100)
a = -1
guesses = 1
while (a!=n):
    a = int(input("Guess a number : "))
    if (a>n):
        print("Lower Number please")
        guesses +=1
    elif(a<n):
        print("Higher Number please")
        guesses +=1

print(f"You have guess the number {n} correctly in {guesses} attempt")