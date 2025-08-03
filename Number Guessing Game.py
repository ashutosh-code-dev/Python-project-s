import random

print("welcome to number guessing game !")
print("i am thinking of a number between 1 to 100")

secret_number = random.randint(1,100)

attempts =0

while True:
    guess = input("Enter Your Guess :")

    if not guess.isdigit():
        print("Enter a valid number")
        continue

    guess = int(guess)
    attempts += 1

    if guess <secret_number:
        print("too low ! try again")
    elif guess>secret_number:
        print("too high! try again")
    else:
        print(f"You guessed the correct number! in {attempts} attempts.")
        break
