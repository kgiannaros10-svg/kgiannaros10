import random 
def dice_rolling():
    while True:
        sides = input("How many sides does your dice have?:")
        if sides.isdigit():
            sides = int(sides)
            result = random.randint(1,sides)
            print(f"🎲 You rolled a {result}")
        else:
            print("❌ Please enter a valid number.")
            continue

        while True:
            again = input("Do you want to roll again? (yes/no): ").lower().strip()
            if again == "yes":
                break  
            elif again == "no":
                print("Goodbye!")
                return
            else:
                print("❌ Please pick 'yes' or 'no'.")
                


dice_rolling()


