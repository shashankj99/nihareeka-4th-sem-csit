import random

def get_difficulty():
    """Ask the player to choose a difficulty level."""
    print("\n  Select Difficulty:")
    print("  [1] Easy   — 1 to 50   (10 attempts)")
    print("  [2] Medium — 1 to 100  (7 attempts)")
    print("  [3] Hard   — 1 to 200  (5 attempts)")
 
    while True:
        choice = input("\n  Enter choice (1/2/3): ").strip()
        if choice == "1":
            return 50, 10, "Easy"
        elif choice == "2":
            return 100, 7, "Medium"
        elif choice == "3":
            return 200, 5, "Hard"
        else:
            print(" Invalid choice. Please enter 1, 2, or 3.")

def get_guess(max_num):
    """Prompt the player for a valid integer guess."""
    while True:
        try:
            guess = int(input(f"\n  Your guess (1-{max_num}): "))
            if 1 <= guess <= max_num:
                return guess
            else:
                print(f" Please enter a number between 1 and {max_num}.")
        except ValueError:
            print(" That's not a valid number. Try again.")

def give_hint(guess, secret, attempts_left):
    """Return a hint string based on how close the guess is."""
    diff = abs(guess - secret)
 
    if diff == 0:
        return "Exactly right!"
    elif diff <= 5:
        direction = "higher" if secret > guess else "lower"
        return f"Very hot! Go {direction}."
    elif diff <= 15:
        direction = "higher" if secret > guess else "lower"
        return f"Warm! Go {direction}."
    elif diff <= 30:
        direction = "higher" if secret > guess else "lower"
        return f"Cold. Go {direction}."
    else:
        direction = "higher" if secret > guess else "lower"
        return f"Freezing! Go {direction}."
 
 
def play_game():
    """Main game loop."""
    print("\n" + "=" * 48)
    print("      NUMBER GUESSING GAME")
    print("=" * 48)
 
    max_num, max_attempts, level = get_difficulty()
    secret = random.randint(1, max_num)
    attempts = 0
    guessed = False
 
    print(f"\n [{level}] I've picked a number between 1 and {max_num}.")
    print(f"  You have {max_attempts} attempts. Good luck!\n")
    print("  " + "-" * 44)
 
    while attempts < max_attempts:
        attempts_left = max_attempts - attempts
        print(f"\n  Attempt {attempts + 1}/{max_attempts}  ({attempts_left} left)")
 
        guess = get_guess(max_num)
        attempts += 1
        hint = give_hint(guess, secret, attempts_left)
        print(f"  {hint}")
 
        if guess == secret:
            guessed = True
            break
 
    print("\n  " + "=" * 44)
    if guessed:
        score = round((max_attempts - attempts + 1) / max_attempts * 100)
        print(f"  YOU WIN! The number was {secret}.")
        print(f"  Found in {attempts} attempt(s). Score: {score}/100")
    else:
        print(f"  GAME OVER! The number was {secret}.")
        print("  Better luck next time!")
    print("  " + "=" * 44)
 
 
def main():
    """Entry point — supports replaying."""
    while True:
        play_game()
        print()
        again = input("  Play again? (y/n): ").strip().lower()
        if again != "y":
            print("\n  Thanks for playing! Goodbye \n")
            break
 
 
if __name__ == "__main__":
    main()
