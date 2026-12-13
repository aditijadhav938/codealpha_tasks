"""Basic rule-based chatbot (CodeAlpha Task 4)."""

import random
from datetime import datetime

BOT_NAME = "Alpha"

# Any of these words ends the chat
EXIT_WORDS = {"bye", "goodbye", "exit", "quit"}

# Words used to understand the user's answer to "How about you?"
GOOD_WORDS = ("fine", "good", "great", "okay", "well", "awesome")
BAD_WORDS = ("sad", "bad", "tired", "sick", "terrible", "stressed")


def clean(message):
    """Lowercase the message and strip punctuation and extra spaces."""
    letters = "".join(ch for ch in message.lower() if ch.isalnum() or ch.isspace())
    return " ".join(letters.split())


def get_reply(message):
    """Return the bot's reply to one message."""
    text = clean(message)
    # Whole words only, so "hi" does not match inside "this"
    words = text.split()

    if text == "":
        return "Please type something."

    # "how are you" is checked first, so "hello, how are you?" gets this reply
    elif "how are you" in text:
        return "I'm fine, thanks! How about you?"

    elif any(word in words for word in ("hello", "hi", "hey")):
        return random.choice(["Hi!", "Hello!", "Hey there!"])

    elif any(f"good {part}" in text for part in ("morning", "afternoon", "evening")):
        return "Hello! Hope you're doing well."

    elif "your name" in text:
        return f"I'm {BOT_NAME}, a simple rule-based chatbot."

    elif "what can you do" in text or "help" in words:
        return (
            "I can chat a little. Try: hello, how are you, "
            "what is your name, what time is it, thanks, or bye."
        )

    elif "time" in words:
        return "It's " + datetime.now().strftime("%I:%M %p") + "."

    elif "thanks" in words or "thank" in words:
        return "You're welcome!"

    # Answers to "How about you?": "not" turns a good word around ("not good")
    elif ("not" in words and any(word in words for word in GOOD_WORDS)) or any(
        word in words for word in BAD_WORDS
    ):
        return "Sorry to hear that. I hope your day gets better!"

    elif any(word in words for word in GOOD_WORDS):
        return "Glad to hear that!"

    else:
        return "Sorry, I didn't get that. Type 'help' to see what I can do."


def main():
    print(f"\n{BOT_NAME}: Hi! I'm {BOT_NAME}. Type 'bye' to leave.")

    try:
        while True:
            message = input("You: ")

            if EXIT_WORDS & set(clean(message).split()):
                print(f"{BOT_NAME}: Goodbye!")
                break

            print(f"{BOT_NAME}: {get_reply(message)}")

    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or Ctrl+D: leave politely instead of showing a traceback
        print(f"\n{BOT_NAME}: Goodbye!")


if __name__ == "__main__":
    main()
