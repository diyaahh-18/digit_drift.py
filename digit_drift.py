import random
secret = "".join(random.sample("0123456789", 4))

print("Welcome to Digit Drift!")

for attempt in range(1, 7):
    print("Attempt", attempt)
    guess = input("Enter a 4-digit code: ")

    while len(guess) != 4 or not guess.isdigit() or len(set(guess)) != 4:
        guess = input("Enter 4 different digits: ")

    for i in range(4):
        if guess[i] == secret[i]:
            print("🟩", end="")
        elif guess[i] in secret:
            print("🟨", end="")
        else:
            print("⬜", end="")
    print()

    if guess == secret:
        print("You won in", attempt, "attempts!")
        break
else:
    print("Game over! The code was", secret)