import random
def get_game_settings():
    print("Welcome to the Quessing Game") 
    while True:
        player_count_input =input("Choise the number of players (one/two): ").lower().strip()
        if player_count_input in ["one", "two"]:
            num_players = 1 if player_count_input == "one" else 2
            break
        else:
            print("Invalid input.Please enter one or two.")
    while True:
        mode_input = input("Choose a mode (until/one): \n 'until'- Guess until you find the number. \n 'one'- You get only one guess per number. \n>").lower().strip()
        if mode_input in ["until" , "one"]:
            mode = mode_input
            break
        else:
            print("Invalid input.Please enter until or one.")
    while True:
        difficulty = input("Choose a difficulty (easy/medium/hard/extreme/custom):").lower().strip()
        if difficulty == "easy":
            low,high =1,10
            break
        elif difficulty == "medium":
            low,high = 1,100
            break
        elif difficulty == "hard":
            low,high = 1,1000
            break
        elif difficulty == "extreme":
            low,high = 1,10000
            break
        elif difficulty == "custom":
            while True:
                low_in = input("Enter the lowest number:")
                high_in = input("Enter the highest number:")
                if low_in.isdigit() and high_in.isdigit():
                    low,high = int(low_in),int(high_in)
                    if low < high:
                     break
                    else:
                     print("The lowest number must be smaller than the highest number.")
                else:
                    print("Please enter whole valid numbers for the range.")
                    
            break
        else:
            print("Invalid difficulty.Please choose from the list.")
    return{"players": num_players ,"mode": mode, "low": low, "high": high}

def play_game(settings):
    num_players = settings["players"]
    mode = settings["mode"]
    low = settings["low"]
    high = settings["high"]
    secret_number = random.randint(low,high)

    print(f"\nI am thinking of a number between {low} and {high}")

    guess_count = 0
    current_player = 1 

    while True:
        player_prompt = f"Player {current_player},take a guess:" if num_players == 2 else "Take a guess:"
        guess_input = input(player_prompt)
        
        if not guess_input.isdigit():
            print("Invalid input.Please enter a valid number.")
            continue
        guess = int(guess_input)
        guess_count += 1

        if mode == "until":
            if guess < secret_number:
                print("Too low.Try again.")
            elif guess > secret_number:
                print("Too high.Try again.")
            else:
                winner_player = f"Player {current_player}" if num_players == 2 else "You"
                print(f"Congrats! {winner_player} found the number!")
                print(f"It took a total of {guess_count} guesses")
                break
            
            if num_players == 2:
                current_player = 2 if current_player == 1 else 1
        elif mode == "one":
           if guess == secret_number:
              winner_player = f"Player {current_player}" if num_players == 2 else "You"
              print(f"🎯 Incredible! {winner_player} guessed it on the first try!")
              break
           else:
              print(f"❌ Sorry, that's not it.")
              if num_players == 2 and current_player == 1:
               current_player = 2
               continue  
              elif num_players == 2 and current_player == 2:
                print(f"The correct number was {secret_number}.")
                break
              else:
                print(f"The correct number was {secret_number}.")
                break

def main():
    change_settings = True
    settings = {}

    while True:
        if change_settings:
            settings = get_game_settings()
        play_game(settings)

        while True:
            play_again_input = input("\nDo you want to play again? (yes/no):").lower().strip()
            if play_again_input in ["yes", "no"]:
                break
            else:
                print("Invalid input.Please enter 'yes' or 'no'.")
        if play_again_input == "no":
            print("Thanks for playing!Goodbye!")
            break
        else:
            while True:
                change_settings_input = input("Do you want to change the settings? (yes/no):").lower().strip()
                if change_settings_input in ["yes", "no"]:
                    change_settings = (change_settings_input == "yes")
                    break
                else:
                    print("Invalid input.Please enter 'yes' or 'no'.")

if __name__ == "__main__":
    main()

