import random 
n= random.randint(1,100)
guesses= 0
guess = int(input("guess a number between 1 and 100: "))
for guesses in range(11):
	if guess == n:
		print("You guessed it!")
		break
	elif guess < n:
		print("Too low.")
	else:
		print("Too high.")

	if guesses < 10:
		guess = int(input("guess a number between 1 and 100: "))
else:
	print(f"Out of guesses. The number was {n}.")