import random
playing = True
number = str(random.randint(0,15))

print("I will generate number from 0 to 15, and you have to guess the number one digit at a time.")
print("The game ends when you defeat the villan and get 1 hero!")

while playing:
    guess = input("GIve me you xtremely best guess! Can you?!  \n")
    if number == guess:
        print("Xtreme finish, You win the game")
        print("The number that you've been guessing was",number)
        break
    else:
        print("hahahaha!, you are wrong. Try again next time Buddy.  \n")