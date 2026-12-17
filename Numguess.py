import random
secret_number = random.randint(1, 100)
attempts = 0
while True:
    guess = int(input("Guess the number:"))
    attempts += 1
    if guess > secret_number:
        print("Too high")
    elif guess < secret_number:
        print("Too low")
    else:
        print("Congratulations! You've guessed the number.")
        print(f"It took you {attempts} attempts.")
        break