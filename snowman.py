import random

import game_logic







def play_game():
    secret_word = game_logic.get_random_word()
    guessed_letters = []
    mistakes = 0
    max_mistakes = 3

    print("Welcome to Snowman Meltdown!")
    print("Guess the word before the snowman melts!\n")
    
    while True:
        game_logic.display_game_state(mistakes, secret_word, guessed_letters)
        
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