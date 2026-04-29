# Number Guessing Game

A single-player, terminal-based number guessing game built in Python for **CMPSC 132 – Final Project**.

The computer secretly picks a random number between 1 and 100. The player guesses repeatedly and receives "Too High" or "Too Low" feedback after every attempt until they guess correctly.

---

## Features

- Random number generation using `random.randint(1, 100)`
- "Too High" / "Too Low" / "Congratulations!" feedback
- Attempt tracking — displayed when the correct number is guessed
- Full input validation — handles non-integers and out-of-range values gracefully
- **Replay mode** — play multiple rounds in one session
- Session summary — shows best game, worst game, and average attempts across all rounds

---

## Requirements

- Python 3.6 or higher
- No external libraries required (uses only the built-in `random` module)

---

## How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/number-guessing-game.git
   cd number-guessing-game
   ```

2. **Run the game**
   ```bash
   python number_guessing_game.py
   ```

   > On some systems you may need to use `python3` instead of `python`.

---

## Example Gameplay

```
==================================================
     NUMBER GUESSING GAME
==================================================
  Guess the secret number between 1 and 100.
  You'll get 'Too High' or 'Too Low' hints.

  I'm thinking of a number between 1 and 100. Can you guess it?

Enter your guess (1–100): 50
  ↑ Too low! Try a higher number.

Enter your guess (1–100): 75
  ↓ Too high! Try a lower number.

Enter your guess (1–100): 63
  🎉 Congratulations! You guessed the number in 3 attempt(s)!

  Would you like to play again? (y/n): n

==================================================
         SESSION SUMMARY
==================================================
  Games played : 1
  Best game    : 3 attempt(s)
  Worst game   : 3 attempt(s)
  Average      : 3.0 attempt(s)
==================================================
  Thanks for playing! Goodbye.
```

---

## Project Structure

```
number-guessing-game/
├── number_guessing_game.py   # Main game file
└── README.md                 # This file
```

---

## Author

Siddarth Thota — CMPSC 132, Penn State University