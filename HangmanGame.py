import random

def get_random():    
    words = ["airplane", "teacher", "student", "language", "computer",
             "program", "laptop", "keyboard", "internet", "notebook"]
    return random.choice(words)

def drawing(tries):
    stages={
        6: """ +---+
                |   |
                    |
                    |
                    |
                    |                
                ======""",

        5: """ +---+
                |   |
                O   |
                    |
                    |
                    |                
                ======""",

        4: """ +---+
                |   |
                O   |
                |   |
                    |
                    |                
                ======""",

        3: """ +---+
                |   |
                O   |
               /|\  |
                    |
                    |                
                ======""",

        2: """ +---+
                |   |
                O   |
               /|\  |
               /    |
                    |                
                ======""",

        1: """ +---+
                |   |
                O   |
               /|\  |
               / \  |
                    |                
                ======""",

        0: """ +---+
                |   |
                O   |
               /|\  |
               / \  |
              DEAD  |
                ======"""
    }
    print(stages[tries])


def hangman():
    word = get_random()
    guessed = set()
    tries = 6
    print("Welcome to the game!")
    print("_ " * len(word))
    drawing(tries)
    
    while tries > 0:
        guess = input("Guess a letter: ").lower()

        if guess in guessed:
            print("You already guessed this letter")
            continue

        guessed.add(guess)

        if guess not in word:
            tries -= 1
            print(f"Wrong! tries left: {tries}")
            drawing(tries)

        progress = ""
        for letter in word:
            if letter in guessed:
                progress += letter + " "
            else:
                progress += "_ "

        print(progress)

        if "_" not in progress:
            print("You won! The word was:", word)
            return

    print("You lost! The word was:", word)
hangman()
