import random
import time

print("=" * 20)
print("Welcome to the Number Guessing Game!")
print("""
Rules:
- Guess a number between 1 and 100
- You have limited attempts based on difficulty
- Type 'hint' to get a clue
""")

# -------------------------------------------------
chances = 0
again = True
high_scores = {"1": None, "2": None, "3": None}
# -------------------------------------------------

while again:
    secret_number = random.randint(1, 100)
    counter = 0

    difficulty = input(
        "Please enter the difficulty level:\n"
        "1. Easy (10 chances)\n"
        "2. Medium (5 chances)\n"
        "3. Hard (3 chances)\n"
        "Enter your choice: "
    )

    if difficulty == "1":
        chances = 10
    elif difficulty == "2":
        chances = 5
    elif difficulty == "3":
        chances = 3
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")
        continue

    # ------------------------------------------------------------
    start_time = time.time()

    while chances > 0:
        user_number = input("Enter your number, or 'hint' to get a hint: ")

        if user_number.lower() == "hint":
            if chances == 1:
                print("Not enough chances to use a hint!")
                continue

            print(f"Hint: The number is {'even' if secret_number % 2 == 0 else 'odd'}")
            chances -= 1
            print(f"You have {chances} chances left")
            continue

        try:
            user_number = int(user_number)
        except ValueError:
            print("Please enter a valid number!")
            continue

        if user_number < 1 or user_number > 100:
            print("Enter a number between 1 and 100!")
            continue

        counter += 1

        if user_number > secret_number:
            print("Incorrect! The number is less than your guess.")
            chances -= 1
            print(f"You have {chances} chances left")
            print("=" * 20)

        elif user_number < secret_number:
            print("Incorrect! The number is greater than your guess.")
            chances -= 1
            print(f"You have {chances} chances left")
            print("=" * 20)

        else:
            print("You are right!")
            print(f"It took you {counter} attempts.")

            if high_scores[difficulty] is None or counter < high_scores[difficulty]:
                high_scores[difficulty] = counter
                print("🏆 New high score!")

            print(f"High score for this difficulty: {high_scores[difficulty]} attempts")
            break

    # -----------------------------------------------------------
    end_time = time.time()
    total_time = round(end_time - start_time, 2)
    print(f"It took you {total_time} seconds.")

    if chances == 0:
        print(f"You lost! My number was {secret_number}")
        print("=" * 20)

    play_again = input("Do you want to play again? (yes/no): ")
    if play_again.lower() in ["no", "n"]:
        again = False
        print("Thanks for playing! Goodbye!")
