import random

play_again = "yes"

while play_again == "yes":
    guess_history = []  # Har game ke shuru mein khali
    
    # ===== DIFFICULTY SELECTION =====
    print("\n" + "=" * 42)
    print("         🎮  SELECT DIFFICULTY  🎮")
    print("=" * 42)
    print("  1️⃣  Easy     →  1 to 50    |  10 attempts")
    print("  2️⃣  Medium   →  1 to 100   |  7 attempts")
    print("  3️⃣  Hard     →  1 to 1000  |  5 attempts")
    print("=" * 42)

    lvl = input("Enter choice (1/2/3): ").strip()

    while lvl not in ["1", "2", "3"]:
        print("❌ Invalid! Please enter 1, 2, or 3.")
        lvl = input("Enter choice (1/2/3): ").strip()

    if lvl == "1":
        max_num = 50
        attempts = 10
    elif lvl == "2":
        max_num = 100
        attempts = 7
    else:
        max_num = 1000
        attempts = 5

    # ===== GAME START =====
    secret = random.randint(1, max_num)
    
    while attempts > 0:
        print(f"\nAttempts left: {attempts}")
        guess = int(input(f"Guess The Number (1-{max_num}): "))
        guess_history.append(guess)
        
        if guess > secret:
            print("My Number Is Lower")
        elif guess < secret:
            print("My Number Is Higher")
        else:
            print("Congratulations! You Guessed Right! 🎉")
            break
        
        attempts -= 1
    
    # ===== GAME END =====
    if attempts == 0:
        print(f"Game Over! The number was: {secret}")
    
    print(f"Your guess history: {guess_history}")
    
    play_again = input("\nWanna Play Again? (yes/no): ").lower()

print("Thanks For Playing! Goodbye!")