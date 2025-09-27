import random
import json
import os  # <-- for clearing the terminal

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

def play_game():
    # Load words from JSON
    file_path = 'words.json'
    with open(file_path, 'r') as f:
        json_data = json.load(f)

    # --- Menu System ---
    genres = list(json_data["genres"].keys())
    print("Choose a genre:")
    for i, gname in enumerate(genres, start=1):
        print(f"{i}. {gname}")

    genre_choice = int(input("Enter number: ")) - 1
    genre = genres[genre_choice]

    # Pick a random word from the chosen genre
    word = random.choice(json_data["genres"][genre]).lower()

    # --- Game Setup ---
    g = [" " if ch == " " else "_" for ch in word]  # preserve spaces
    a = 6  # attempts
    l = []  # guessed letters
    feedback = ""  # store feedback between clears

    # Hangman stages
    stages = [
        """
         -----
         |   |
         O   |
        /|\\  |
        / \\  |
             |
        --------
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
        /    |
             |
        --------
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
             |
             |
        --------
        """,
        """
         -----
         |   |
         O   |
        /|   |
             |
             |
        --------
        """,
        """
         -----
         |   |
         O   |
         |   |
             |
             |
        --------
        """,
        """
         -----
         |   |
         O   |
             |
             |
             |
        --------
        """,
        """
         -----
         |   |
             |
             |
             |
             |
        --------
        """
    ]

    # --- Game Intro ---
    clear_terminal()
    print("\n Welcome to Hangman!")
    print(" Genre chosen:", genre)
    print("❤️ You have", a, "wrong guesses allowed.")

    # --- Game Loop ---
    while a > 0 and "_" in g:
        clear_terminal()

        print(" HANGMAN GAME")
        print(f"📂 Genre: {genre.capitalize()}")

        # Show word with spaces between underscores, triple space for gaps
        display_word = ""
        for ch in g:
            if ch == " ":
                display_word += "   "
            else:
                display_word += ch + " "

        print("\nWord:", display_word.strip())
        print(stages[6 - a])  # show hangman diagram
        print("Guessed letters:", " ".join(l) if l else "None")
        print("Attempts left:", a)

        if feedback:
            print("\n➡️", feedback)

        x = input("\nGuess a letter or the full word: ").lower()

        if len(x) == 1:  # single letter guess
            if x in l:
                feedback = f"⚠️ Already guessed '{x}'."
            else:
                l.append(x)
                if x in word.replace(" ", ""):  # ignore spaces
                    feedback = f"✅ Good guess! '{x}' is in the word."
                    for i, ch in enumerate(word):
                        if ch == x:
                            g[i] = x
                else:
                    feedback = f"❌ Wrong guess! '{x}' is not in the word."
                    a -= 1
        else:  # full-word guess
            if x == word:
                g = list(word)
                break
            else:
                correct_found = False
                for i, ch in enumerate(word):
                    if ch in x and ch != " ":
                        g[i] = ch
                        correct_found = True
                if correct_found:
                    feedback = "Not the word, but some letters matched."
                else:
                    feedback = "❌ No useful letters. Wrong guess!"
                    a -= 1

    # --- Game Result ---
    clear_terminal()
    if "_" not in g:
        print("Congratulations! You guessed the word:", word.upper())
        print(" You survived the hangman.")
        print("Game made by: John Matthew B. Armas ENG-11-A FEU Alabang")
    else:
        print(stages[6])  # final hangman
        print(" Game Over! The word was:", word.upper())
        print("Better luck next time!")
        print("Game made by: JM (Jay) B. Armas ENG-11-A FEU Alabang")
# --- Main Loop ---
while True:
    play_game()
    again = input("\nDo you want to play again? (y/n): ").lower()
    if again != "y":
        print(" Thanks for playing Hangman!")
        break
