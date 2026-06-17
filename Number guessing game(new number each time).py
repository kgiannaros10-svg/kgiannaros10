import random
print("Welcome to the Quessing Game")
print("In this game you only have one try so pick wisely")
low = int(input("Enter the lowest number: "))
high = int(input("Enter the highest number: "))
while True:
 secret_num = random.randint(low, high)
 print(f"I am thimking of a number between {low} and {high}.")
 while True:
      guess = input("Take a guess: ")
      if not guess.isdigit():
         print("Please enter a valid number")
         continue
      if int(guess) < int(low) or int(guess) > int(high):
        print("Out of range")
        print("Pick a valid number")
        continue
      if guess == str(secret_num):
        print("🎉 Congrats! You guessed it.")
      else:
        print(f"Nope, the number was {secret_num}.")
      break

 play_again = input("Do you want to play again? (yes/no/change range):").lower()

 if play_again == "no":
    print("Thanks for playing")
    break
 elif play_again == "change range":
    low = input("Enter new lowest number:")
    high = input("Enter new highest number:")