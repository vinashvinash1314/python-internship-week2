import random

secret = random.randint(1, 100)
tries = 0

print("I am thinking of a number between 1 and 100.")

while True:
    guess = int(input("Enter your guess: "))
    tries += 1

    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct! You guessed it in", tries, "tries.")
        break
