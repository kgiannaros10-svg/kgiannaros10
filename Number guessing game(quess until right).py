import random
print("Welcome to the Quessing Game")
player_selection = input("\nChoise the amount of players (one/two): ").lower()
mode_selection = input("\nChoise what mode you want to play (guess until right/only one guess): ").lower()
dificulty_selection = input("\nChoise the dificulty of the game (easy?medium-hard-extreme-custom): ").lower()
low = int(input("Enter the lowest number: "))
high = int(input("Enter the highest number: "))
print(f"I am thimking of a number between {low} and {high}.")
num_of_guesses = 0
secret_num = random.randint(low,high)
while True:
 guess = input("Take a quess:")
 num_of_guesses += 1
 if not guess.isdigit():
   print("Please enter a valid number.")
   continue



 if int(guess) < low or int(guess) > high:
   print("⚠️ Out of range! Try again.")
   continue

 if guess == str(secret_num):
   print("Congrats")
   print("You won after:", num_of_guesses, "quesses")
   num_of_guesses = 0
   break
 elif int(guess) < secret_num:
   print("Too low. Try again.")
   print("Number of quesses so far:", num_of_guesses)
 elif int(guess) > secret_num:
   print("Too high. Try again.")
   print("Number of quesses so far:", num_of_guesses)


while True:
    play_again = input("\nDo you want to play again with a new number? (yes/no): ").lower()

    if play_again == "no":
        print("👋 Thanks for playing!")
        break
    elif play_again == "yes":
        keep_range = input("Do you want to keep the same range? (yes/change): ").lower()

        if keep_range == "change":
            low = int(input("Enter new lowest number: "))
            high = int(input("Enter new highest number: "))

        secret_num = random.randint(low, high)
        num_of_guesses = 0
        print(f"\nI'm thinking of a new number between {low} and {high}.")

        while True:
            guess = input("Take a guess: ")

            if not guess.isdigit():
                print("Please enter a valid number.")
                continue

            
            num_of_guesses += 1

            if int(guess) < low or int(guess) > high:
                print("⚠️ Out of range! Try again.")
                continue
            if guess == str(secret_num):
                print("Congrats")
                print("You won after:", num_of_guesses, "quesses")
                break
            elif int(guess) < secret_num:
               print("Too low. Try again.")
               print("Number of guesses so far:", num_of_guesses)
            elif int(guess) > secret_num:
               print("Too high. Try again.")
               print("Number of guesses so far:", num_of_guesses)            
    else:
        print("Please type 'yes' or 'no'.")
# To do list:
# Two player mode/ leaderboard / easy-medium-hard-extreme-insane-custom-one guess mode

