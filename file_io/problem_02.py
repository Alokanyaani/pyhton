import random

def game():
    print("You are playing a game: ")
    score=random.randint(1,63)

    with open("file_i_o/hiscore.txt") as f:
        hiscore=f.read()
        if(hiscore!=""):
            hiscore=int(hiscore)
        else:
            hiscore=0

    print(f"Your score {score}")
    if(score>hiscore):
        with open("file_i_o/hiscore.txt","w") as f:
            f.write(str(score))
    return score

game()