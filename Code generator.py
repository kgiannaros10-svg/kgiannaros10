import random
import string
print("Welcome to the code generator")
def generate_password(length):
    password_type = input("Choose the password type: (letters,digits and symbols/letters and digits/letters and symbols):").lower().strip()
    if password_type == "letters,digits and symbols":
       characters = string.ascii_letters + string.digits + string.punctuation
       password = ''.join(random.choice(characters) for _ in range(length))
       return password
    elif password_type == "letters and digits":
       characters = string.ascii_letters + string.digits
       password = ''.join(random.choice(characters) for _ in range(length))
       return password
    elif password_type == "letters and symbols":
       characters = string.ascii_letters + string.punctuation
       password = ''.join(random.choice(characters) for _ in range(length))
       return password
    else:
       print("Please pick a valid type")
       return None
def password_strength(length):
  if length >= 12:
    print("💪 Strong password length!")
  elif length >= 8:
    print("👍 Decent password length.")
  else:
    print("⚠️ Consider using a longer password for better security.")
while True:
    try:
     length = int(input("Please enter your desired length:"))
     if length < 4:
        print("Password should be at least 4 characters long.")
        continue
     else:
        password = generate_password(length)
        if password:
         print("Your generated password is:",password )
         password_strength(length)
    except ValueError:
        print("Please enter a valid number.")
        continue
    while True:
      new_password = input("Do you want another password? (yes/no):").lower().strip()
      if new_password == "yes":
       try:
        length = int(input("Please enter your desired length:"))
        if length < 4:
         print("Password should be at least 4 characters long.")
         continue
        else:
         password = generate_password(length)
         if password:
          print("Your generated password is:",password )
          password_strength(length)
       except ValueError:
         print("Please enter a valid number.")
         continue
      elif new_password == "no":
         print("Goodbye!")
         exit()
      else:
         print("Please pick yes or no.")



'''
import random
import string

print("Welcome to the code generator")

def generate_password(length):
    password_type = input("Choose the password type:\n"
                          "(letters,digits and symbols / letters and digits / letters and symbols): ").lower().strip()
    
    if password_type == "letters,digits and symbols":
        characters = string.ascii_letters + string.digits + string.punctuation
    elif password_type == "letters and digits":
        characters = string.ascii_letters + string.digits
    elif password_type == "letters and symbols":
        characters = string.ascii_letters + string.punctuation
    else:
        print("❌ Please pick a valid type.")
        return None
    
    return ''.join(random.choice(characters) for _ in range(length))

while True:
    try:
        length = int(input("Please enter your desired password length: "))
        if length < 4:
            print("⚠️ Password should be at least 4 characters long.")
            continue
    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    password = generate_password(length)
    if password:
        print("🔐 Your generated password is:", password)

    again = input("Do you want another password? (yes/no): ").lower().strip()
    if again == "no":
        print("👋 Goodbye!")
        break
'''


