"""Hangman: a simple text-based word guessing game (CodeAlpha Task 1)."""

import random

WORDS = ["APPLE", "PYTHON", "LAPTOP", "CODING", "GARDEN"]
MAX_WRONG = 6

# One drawing per wrong-guess count (0 to 6). Raw strings keep the backslashes literal.
HANGMAN_STAGES = [
    r"""
       +---+
       |   |
           |
           |
           |
    =========
    """,
    r"""    
       +---+
       |   |
       O   |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
       |   |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|   |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|\  |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|\  |
      /    |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|\  |
      / \  |
    =========
    """,
]


def mask_word(secret_word, correct_letters):
    """Return the word with unguessed letters shown as underscores."""
    return " ".join(ch if ch in correct_letters else "_" for ch in secret_word)


def get_guess(used_letters):
    """Keep asking until the player enters a valid, new letter."""
    while True:
        guess = input("\nEnter a letter: ").upper().strip()

        # isascii() stops letters like "é" from slipping through isalpha()
        if len(guess) != 1 or not (guess.isascii() and guess.isalpha()):
            print("Please enter a single letter (A-Z).")
        elif guess in used_letters:
            print("You already guessed that letter!")
        else:
            return guess


def play_round():
    """Play one round. Returns True if the player won, False otherwise."""
    secret_word = random.choice(WORDS)
    correct_letters = set()
    wrong_letters = []

    while len(wrong_letters) < MAX_WRONG:
        print(HANGMAN_STAGES[len(wrong_letters)])
        print("Word:", mask_word(secret_word, correct_letters))
        print("Wrong letters:", " ".join(wrong_letters) or "none yet")
        print(f"Incorrect guesses: {len(wrong_letters)} / {MAX_WRONG}")

        guess = get_guess(correct_letters | set(wrong_letters))

        if guess in secret_word:
            correct_letters.add(guess)
            print("Correct guess!")

            # Checked right after the guess, so a win ends the round immediately
            if all(ch in correct_letters for ch in secret_word):
                print("\nWord:", mask_word(secret_word, correct_letters))
                print("Congratulations! You guessed the word!")
                return True
        else:
            wrong_letters.append(guess)
            print("Wrong guess!")

    print(HANGMAN_STAGES[MAX_WRONG])
    print("GAME OVER!")
    print("The correct word was:", secret_word)
    return False


def main():
    print("\n========== HANGMAN GAME ==========")
    print("Guess the word one letter at a time!")
    print(f"You have {MAX_WRONG} incorrect guesses allowed.")

    wins = 0
    rounds = 0

    try:
        while True:
            if play_round():
                wins += 1
            rounds += 1  # counted only after the round finishes

            again = input("\nPlay again? (y/n): ").strip().lower()
            if again != "y":
                break
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C / Ctrl+D: exit cleanly instead of showing a traceback
        print("\n\nGame interrupted.")

    print(f"\nThanks for playing Hangman! You won {wins} of {rounds} round(s).")


if __name__ == "__main__":
    main()
