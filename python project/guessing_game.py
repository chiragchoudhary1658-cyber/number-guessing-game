import random

MAX_ATTEMPTS = 7

# Dictionary: Stores difficulty levels and their number ranges
DIFFICULTIES = {
    "1": ("Easy", 1, 50),
    "2": ("Medium", 1, 100),
    "3": ("Hard", 1, 200),
}


# FUNCTION 1: choose_difficulty()
# Purpose: Allows the player to select a difficulty level

def choose_difficulty():

    print("\nSelect difficulty:")
    print("1. Easy   (1 - 50)")
    print("2. Medium (1 - 100)")
    print("3. Hard   (1 - 200)")

    # While loop: Repeats until a valid choice is entered
    while True:

        # Takes choice from the player
        choice = input("Enter 1, 2 or 3: ").strip()

        # cheack the difficulties from dictnary
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]

        # Executes if the choice is invalid mean if user enter anything exept 1,2,3
        print("Invalid choice. Please enter 1, 2 or 3.")


# FUNCTION 2: get_guess()
# Purpose: Takes a guess of player and checks whether it is valid

def get_guess(low, high):

    while True:

        try:
            guess = int(input("Enter your guess: "))

        except ValueError:  # Displays a message if the input is not a number
            print("Please enter a valid number.")
            continue

        if guess < low or guess > high:
            print(f"Please guess a number between {low} and {high}.")
            continue

        return guess


# FUNCTION 3: play_game()
# Purpose: Runs the main number guessing game

def play_game():

    name, low, high = choose_difficulty()

    # Now computers turn.
    secret_number = random.randint(low, high)

    # Counts player attempts
    attempts = 0

    print(f"\nDifficulty: {name}")
    print(f"I have selected a number between {low} and {high}.")
    print(f"You have {MAX_ATTEMPTS} attempts. Good luck!\n")

    while attempts < MAX_ATTEMPTS:

        guess = get_guess(low, high) # Function calling: Takes a valid guess

        attempts += 1

        remaining = MAX_ATTEMPTS - attempts # remaninig attempts

        # Compares the guess with the comp choice
        if guess < secret_number:
            print("Too low!", end=" ")

        elif guess > secret_number:
            print("Too high!", end=" ")

        else:
            print("Congratulations! You guessed it!")
            print("Total attempts:", attempts)

            return

        # Displays the remaining attempts
        if remaining > 0:
            print(f"Attempts left: {remaining}")
        else:
            print()

    print(f"Game over! You've used all {MAX_ATTEMPTS} attempts.")
    print(f"The number was {secret_number}.")


# FUNCTION 4: main()
# Purpose: Controls the complete program and allows replay

def main():

    print("Welcome to the Number Guessing Game!")
                   
    while True:   # while loop: Repeats the game until the player stops

        # Function call: Start the game. 
        play_game()

        # Takes the player's choice to play again or not
        again = input("\nDo you want to play again? (y/n): ").strip().lower()

        # While loop: Checks player choice that play for (y) and stop playing by (n)
        while again not in ("y", "n"):
            again = input("Please enter 'y' or 'n': ").strip().lower()

        # If statement: Checks that player wants to play or not by checking (y) and (n)
        # if player enter (n) program stop for next execution
        if again == "n":
            print("Thanks for playing. Goodbye!")
            break

if __name__ == "__main__":
    main()
