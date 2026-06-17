try:
 number = int(input("Enter a number: "))
except ValueError:
 print("Please enter a numerical value.")
else:
 if number % 2 == 0:
  print("Even")
 else:
  print("Odd")