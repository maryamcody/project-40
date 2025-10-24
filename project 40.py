import random
sevret_number = random.randint(1, 100)
print("i am thinking of a number between 1 and 100")
while True:
    guess = int(input("Make a guess: "))
    if guess < sevret_number:
        print("Too low.")
    elif guess > sevret_number:
        print("Too high.")
    else:
        print(f"You got it! The answer was {sevret_number}.")
        break