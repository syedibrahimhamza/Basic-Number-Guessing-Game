# Number Guessing Game

A terminal-based number guessing game with three difficulty levels, limited attempts, and a replay option.

## What it does

- Lets you pick a difficulty level, each with a different number range and attempt limit:

| Level | Range | Attempts |
|---|---|---|
| Easy | 1–50 | 10 |
| Medium | 1–100 | 7 |
| Hard | 1–1000 | 5 |

- Picks a random secret number in that range
- Tells you after each guess whether the number is higher or lower
- Tracks every guess you make in a session and shows your full guess history at the end
- Lets you play again without restarting the program

## How to run it

```bash
python game.py
```

Pick a difficulty (1/2/3), then start guessing. The game tells you if your guess is too high or too low until you either guess correctly or run out of attempts. At the end, choose whether to play again.

## What I learned building this

- Using `random.randint()` to generate a random number in a range
- Nested `while` loops — one for "play again", one for the actual guessing attempts
- Validating user input in a loop until a valid choice is entered
- Using a list to store and display guess history across a single game
- Structuring a program into clear stages: setup → gameplay → end-of-game summary