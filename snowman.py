import random

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]
# Snowman ASCII Art stages
STAGES = [
     # Stage 0: Full snowman
     """
      ___  
     /___\ 
     (o o) 
     ( : ) 
     ( : ) 
     """,
     # Stage 1: Bottom part starts melting
     """
      ___  
     /___\ 
     (o o) 
     ( : ) 
     """,
     # Stage 2: Only the head remains
     """
      ___  
     /___\ 
     (o o) 
     """,
     # Stage 3: Snowman completely melted
     """
      ___  
     /___\ 
     """
 ]

def display_game_state(mistakes, secret_word, guessed_letters):
    # Display the snowman stage for the current number of mistakes.
    print(STAGES[mistakes])
    # Build a display version of the secret word.
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word: ", display_word)
    print("Guessed letters: ", " ".join(guessed_letters))
    print("Mistakes: ", mistakes, "/ 3")
    print("\n")

def get_random_word():
    """Selects a random word from the list."""
    return random.choice(WORDS)

def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    max_mistakes = 3

    print("Welcome to Snowman Meltdown!")
    print("Guess the word before the snowman melts!\n")
    
    while True:
        display_game_state(mistakes, secret_word, guessed_letters)
        
        # Check win condition
        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You've saved the snowman!")
            print(f"The word was: {secret_word}")
            break
            
        # Check lose condition
        if mistakes >= max_mistakes:
            print("Game Over! The snowman has melted!")
            print(f"The word was: {secret_word}")
            break
            
        # Get and validate user input
        while True:
            guess = input("Guess a letter: ").lower()
            if len(guess) != 1:
                print("Please enter exactly one letter!")
            elif not guess.isalpha():
                print("Please enter a valid letter!")
            elif guess in guessed_letters:
                print("You've already guessed that letter!")
            else:
                break
                
        guessed_letters.append(guess)
        
        # Check if guess is correct
        if guess in secret_word:
            print("Good guess!")
        else:
            print("Wrong guess! The snowman is melting...")
            mistakes += 1

if __name__ == "__main__":
    while True:
        play_game()
        play_again = input("\nWould you like to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thanks for playing!")
            break