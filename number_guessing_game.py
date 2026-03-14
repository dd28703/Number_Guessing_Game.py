import random
print("------NUMBER GUESSING GAME-----")
secret_num=random.randint(1,100)
guess=0
attempts=0
while guess!=secret_num:
    guess=int(input("Enter your guess(1-100):"))
    attempts+=1
    if guess<secret_num:
        print("Too Low! Try again.")
    elif guess>secret_num:
        print("Too High! Try again.")
    else:
        print("Congratulations! You guessed the number...")
        print("Total attempts",attempts)
