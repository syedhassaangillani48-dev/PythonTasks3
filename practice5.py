import random

number = random.randint(1,100)
guess_count = 0
guess_hist = []

print("      ...Guess the right number...      ")
while True:
    try:
        guess = int(input("Enter a number between 1 and 100 : ").strip())
    except ValueError:
        print("Enter valid number...")

    guess_hist.append(guess)

    if guess<1 or guess>100:
        print("Enter valid number...")
    elif guess > number:
        print("Too High...")
        guess_count+=1
    elif guess < number:
        print("Too Low...")
        guess_count+=1
    else:
        guess_count+=1
        print(f"you guessed the right number : {guess} , in {guess_count} tries.")
        print("your guess History is below : ")
        for guesses in guess_hist:
            print(guesses)
        break
