import game_logic

if __name__ == "__main__":
    while True:
        game_logic.play_game()
        play_again = input("\nWould you like to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thanks for playing!")
            break