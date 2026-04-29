"""
CMPSC 132 – Final Project
Number Guessing Game (Single Player, Terminal-Based)
Author: Siddarth Thota
"""

import random


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def generate_secret_number(low: int = 1, high: int = 100) -> int:
    """Generate and return a random integer in [low, high]."""
    return random.randint(low, high)


def get_player_guess(low: int, high: int) -> int:
    """
    Prompt the player to enter a guess.
    Validates that the input is an integer within the valid range.
    Keeps asking until a valid value is provided.
    Returns the validated integer guess.
    """
    while True:
        raw = input(f"Enter your guess ({low}–{high}): ").strip()

        # Validate: must be an integer
        if not raw.lstrip("-").isdigit():
            print("  ✗ Invalid input. Please enter a whole number.\n")
            continue

        guess = int(raw)

        # Validate: must be within the allowed range
        if guess < low or guess > high:
            print(f"  x Out of range. Please guess a number between {low} and {high}.\n")
            continue

        return guess


def give_feedback(guess: int, secret: int) -> str:
    """
    Compare the player's guess to the secret number.
    Returns one of three feedback strings:
      - 'low'     → guess is below the secret
      - 'high'    → guess is above the secret
      - 'correct' → guess matches the secret
    """
    if guess < secret:
        return "low"
    elif guess > secret:
        return "high"
    else:
        return "correct"


def display_feedback(result: str, attempts: int) -> None:
    """Print a human-readable message based on the feedback result."""
    if result == "low":
        print("  ↑ Too low! Try a higher number.\n")
    elif result == "high":
        print("  ↓ Too high! Try a lower number.\n")
    elif result == "correct":
        print(f"\n  🎉 Congratulations! You guessed the number in {attempts} attempt(s)!\n")


def play_game(low: int = 1, high: int = 100) -> dict:
    """
    Run a single round of the number guessing game.

    Parameters
    ----------
    low  : lower bound of the secret number range (inclusive)
    high : upper bound of the secret number range (inclusive)

    Returns
    -------
    A dict with:
        'secret'   – the secret number that was generated
        'attempts' – how many guesses the player needed
    """
    secret = generate_secret_number(low, high)
    attempts = 0                          # attempt counter stored in a list → int variable
    guess_history = []                    # list to store all guesses made this round

    print(f"\n  I'm thinking of a number between {low} and {high}. Can you guess it?\n")

    while True:
        guess = get_player_guess(low, high)
        attempts += 1
        guess_history.append(guess)       # track every guess in a list

        result = give_feedback(guess, secret)
        display_feedback(result, attempts)

        if result == "correct":
            break

    return {"secret": secret, "attempts": attempts, "history": guess_history}


def ask_replay() -> bool:
    """
    Ask the player whether they want to play again.
    Returns True if they do, False otherwise.
    Validates input so only 'y' or 'n' are accepted.
    """
    while True:
        answer = input("  Would you like to play again? (y/n): ").strip().lower()
        if answer == "y":
            return True
        elif answer == "n":
            return False
        else:
            print("  Please enter 'y' for yes or 'n' for no.\n")


def display_session_summary(session_stats: list) -> None:
    """
    Print a summary of all games played in the current session.

    Parameters
    ----------
    session_stats : list of dicts returned by play_game()
    """
    print("\n" + "=" * 50)
    print("         SESSION SUMMARY")
    print("=" * 50)
    print(f"  Games played : {len(session_stats)}")

    attempt_counts = [game["attempts"] for game in session_stats]
    print(f"  Best game    : {min(attempt_counts)} attempt(s)")
    print(f"  Worst game   : {max(attempt_counts)} attempt(s)")
    avg = sum(attempt_counts) / len(attempt_counts)
    print(f"  Average      : {avg:.1f} attempt(s)")
    print("=" * 50)
    print("  Thanks for playing! Goodbye.\n")


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def main() -> None:
    """
    Orchestrate the full program flow:
      1. Display a welcome banner.
      2. Play one or more rounds (replay feature).
      3. Show a session summary when the player quits.
    """
    print("\n" + "=" * 50)
    print("     NUMBER GUESSING GAME")
    print("=" * 50)
    print("  Guess the secret number between 1 and 100.")
    print("  You'll get 'Too High' or 'Too Low' hints.\n")

    LOW, HIGH = 1, 100          # game range stored as constants
    session_stats = []          # list of dicts – one per completed game

    while True:
        result = play_game(LOW, HIGH)
        session_stats.append(result)

        if not ask_replay():
            break
        print()  # blank line before the next round

    display_session_summary(session_stats)


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    main()