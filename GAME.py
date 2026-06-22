import random
def play_game():
    number=random.randint(1,100)
    attempts=0

    while True:
        guess=int(input("enter the number:"))

        attempts+=1
        if guess<number:
            print("to low")

        elif guess>number:
            print("to high")
        else:
            print("gou won")
            print(attempts)
            break
play_game()
        #stramlit run appki file apki file naam.py

        