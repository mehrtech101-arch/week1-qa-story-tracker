import random

print("=== Number Guessing Game ===")
print("I'm thinking of a number between 1 and 20.")

secret = random.randint(1,20)
won = False

while won == False:
    guess = int(input("Enter your guess: "))

    if guess == secret:
        print("Correct! You got it!")
        won = True
    elif guess < secret:
        print("Too Low, the number is higher.")
    else:
        print("Too high, the number is lower.")

print("The Number was: ", secret)