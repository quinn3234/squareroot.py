import math
import random

def square_root_game():
    print("Welcome to the Square Root Game!")
    score = 0

    while True:
        number = random.randint(1, 20)
        correct_answer = round(math.sqrt(number), 2)

        print(f"\nWhat is the square root of {number}? (round to 2 decimals)")
        user_input = input("Your answer (or 'q' to quit): ")

        if user_input.lower() == "q":
            break

        try:
            user_answer = float(user_input)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if abs(user_answer - correct_answer) < 0.01:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. The correct answer is {correct_answer}")

    print(f"\nGame over! Your final score: {score}")

square_root_game()
