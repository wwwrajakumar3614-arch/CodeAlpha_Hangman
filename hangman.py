import random

def play_hangman():
    # Predefined list of 5 words
    words = ["python", "computer", "keyboard", "software", "database"]
    
    # Randomly select a word
    word = random.choice(words)
    
    # Track guessed letters
    guessed_letters = set()
    
    # Limit incorrect guesses to 6
    incorrect_guesses_remaining = 6
    
    print("Welcome to Hangman!")
    print("I have chosen a secret word. Can you guess it?")
    
    while incorrect_guesses_remaining > 0:
        # Display the word with guessed letters revealed and others as underscores
        display_word = []
        for letter in word:
            if letter in guessed_letters:
                display_word.append(letter)
            else:
                display_word.append("_")
        
        print("\nWord: " + " ".join(display_word))
        print(f"Incorrect guesses remaining: {incorrect_guesses_remaining}")
        if guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
            
        # Check if the player has won
        if "_" not in display_word:
            print(f"\nCongratulations! You guessed the word: {word}")
            break
            
        # Get user input
        guess = input("Guess a letter: ").lower().strip()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetical letter.")
            continue
            
        if guess in guessed_letters:
            print(f"You have already guessed '{guess}'. Try a different letter.")
            continue
            
        # Add to guessed letters
        guessed_letters.add(guess)
        
        # Check if the letter is in the word
        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            incorrect_guesses_remaining -= 1
            
    else:
        # This else block runs if the while loop completes without a 'break' (i.e. remaining <= 0)
        print(f"\nGame Over! You ran out of guesses. The secret word was: {word}")

if __name__ == "__main__":
    play_hangman()
