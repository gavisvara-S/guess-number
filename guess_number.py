import random

secret = random.randint(1, 100)
guess = 0
while guess != secret:
    text = input("Guess (1-100): ")
    if text.isdigit():
        guess = int(text)
        print("Too low" if guess < secret else "Too high" if guess > secret else "Correct!")
