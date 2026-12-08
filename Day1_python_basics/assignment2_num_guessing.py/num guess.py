num = 50
guess = int(input("Guess the number: "))

while guess != num:
    if guess > num:
        print("Too high!")
    else:
        print("Too low!")
        guess = int(input("Try again: "))
        print(" You guessed the number.")
