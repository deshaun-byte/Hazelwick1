import random 
num = random.randint(1, 100)
while True:
    guess = int(input("guess a number between 1 and 100: "))
    if guess < num:
        print("too low")
    elif guess > num:
        print("too high")
    else:
        print("you win!")
        break