
import random

# Preset "database" text
text_data = """
apple banana cherry dragonfruit eggplant grape
iguana jackfruit kiwi lemon mango nectarine orange papaya
raspberry strawberry tangerine  watermelon  zucchini
""".strip()

# Create a word list from the text
word_list = text_data.split()

def hangman():
    word = random.choice(word_list).lower()
    guessed = ['_'] * len(word)
    tries = 8  # total allowed wrong guesses
    wrong = 0
    used_letters = []

    print("Welcome to Hangman!")
    print("Word:", ' '.join(guessed))
    print(f"You have {tries} strikes.")

    while wrong < tries and '_' in guessed:
        guess = input("Guess a letter: ").lower()
        
        if guess in used_letters:
            print("You already guessed that letter!")
            continue
        used_letters.append(guess)
        
        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
            print("Correct!")
        else:
            wrong += 1
            print(f"Wrong! Strikes: {wrong}/{tries}")
        
        print(' '.join(guessed))
        print("Used letters:", ', '.join(used_letters))

    if '_' not in guessed:
        print(f"Congrats! You guessed the word: {word}")
    else:
        print(f"Game over! The word was: {word}")

hangman()
