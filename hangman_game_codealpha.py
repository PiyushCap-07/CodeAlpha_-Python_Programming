import random
def hangman():
    words = ["apple", "table", "chair", "python", "river"]
    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6
    used_letters = []

    print("🎮 WELCOME TO HANGMAN 🎮")
    print("You have 6 chances to guess the word.\n")

    while attempts >= 0 and "_" in guessed:
        print("Word: ", " ".join(guessed))
        print("Used letters: ", " ".join(used_letters))
        print(f"❤️ Attempts left: {attempts}")
        print("-" * 40)

        guess = input("👉 Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("⚠️ Please enter a single valid letter.\n")
            continue

        if guess in used_letters:
            print("⚠️ You already tried that letter.\n")
            continue

        used_letters.append(guess)

        if guess in word:
            print("✅ Good guess!\n")
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
        else:
            print("❌ Wrong guess!\n")
            attempts -= 1

        if attempts < 0:
            break

    # Game result
    if "_" not in guessed:
        print("🎉 CONGRATULATIONS! You guessed the word:", word)
    else:
        print(HANGMAN_PICS[6])
        print("💀 GAME OVER! The word was:", word)

# Run the game
hangman()
