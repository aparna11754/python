import random

# str = "Aparna is amazing"
# f= open("myfile.txt","w")
# f.write(i)
# f.close()

print("------------")
def gameis():
    print("You are plaing the game..")
    score = random.randint(1,69)
    with open("game.txt") as f:
        game = f.read()
        # if(game!=""):
        #     game= int(game)
        # else:
        #     game = 0
    print(f"Your Score {score}")
    if(str(score)>game):
        with open("game.txt", "w") as f:
            f.write(str(score))
    return score

gameis()

