import random

def hangman():
    words = ["python", "coding", "program", "developer", "hangman"]
    
    word = random.choice(words)
    guessed_letters = []
    attempts_left = 6
    
    print("🎯 Welcome to Hangman Game!")
    print("Guess the word, one letter at a time.")
    print(f"The word has {len(word)} letters.\n")

    display = ["_"] * len(word)

    while attempts_left > 0 and "_" in display:
        print("Current word:", " ".join(display))
        print(f"Attempts left: {attempts_left}")
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter only one alphabetic character.\n")
            continue

        if guess in guessed_letters:
            print("⚠️ You've already guessed that letter. Try another.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Good guess!\n")
            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess
        else:
            attempts_left -= 1
            print("❌ Wrong guess!\n")

    if "_" not in display:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("😢 Out of attempts! The correct word was:", word)

if __name__ == "__main__":
    hangman()