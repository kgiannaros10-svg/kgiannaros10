def length_convertor():
    print("Length Convertor")
    while True:
     choice = input("Choose conversion: (meters to feet/feet to meters) or type 'back' to change category:").lower().strip()
     if choice == "meters to feet":
        meters = float(input("Enter meters:"))
        print(f"{meters} meters = {meters * 3.28084} feet")
     elif choice == "feet to meters":
        feet = float(input("Enter feet:"))
        print(f"{feet} feet = {feet / 3.28084} meters")
     elif choice == "back":
        break
     else:
      print("Invalid choice. Try again.")
def temperature_convertor():
    print("Temperature Convertor")
    while True:
     choice = input("Choose conversion: (celsius to fahrenheit/fahrenheit to celsius) or type 'back' to change category:").lower().strip()
     if choice == "celsius to fahrenheit":
        celsius = float(input("Enter value:"))
        print(f"{celsius} celsius = {(celsius * 9/5) + 32} fahrenheit")
     elif choice == "fahrenheit to celsius":
        fahrenheit = float(input("Enter value:"))
        print(f"{fahrenheit} fahrenheit = {(fahrenheit - 32) * 5/9} fahrenheit")
     elif choice == "back":
        break
     else:
      print("Invalid choice. Try again.")
def weight_conversion():
    print("Weight Convertor")
    while True:
     choice = input("Choose conversion: (kgs to pounds/pounds to kgs) or type 'back' to change category:").lower().strip()
     if choice == "kgs to pounds":
        kilograms = float(input("Enter kilograms:"))
        print(f"{kilograms} kilograms = {kilograms * 2.2046} pounds")
     elif choice == "pounds to kgs":
        pounds = float(input("Enter pounds:"))
        print(f"{pounds} pounds = {pounds / 2.2046} kilograms")
     elif choice == "back":
        break
     else:
       print("Invalid choice. Try again.")
def speed_conversion():
  print("Speed Convertor")
  while True:
     choice = input("Choose conversion: (kph to mph/mph to kph) or type 'back' to change category:").lower().strip()
     if choice == "kph to mph":
        kilometers_per_hour = float(input("Enter kilometers per hour:"))
        print(f"{kilometers_per_hour} kilometers = {kilometers_per_hour * 0.621371} miles")
     elif choice == "mph to kph":
        miles_per_hour = float(input("Enter miles per hour:"))
        print(f"{miles_per_hour} miles = {miles_per_hour * 1.609344} kilometers")
     elif choice == "back":
        break
     else:
       print("Invalid choice. Try again.")
def volume_conversion():
  print("Volume Convertor")
  while True:
     choice = input("Choose conversion: (cubic meters to cubic feet/cubic feet to cubic meters/liters to gallons/gallons to liters) or type 'back' to change category:").lower().strip()
     if choice == "cubic meters to cubic feet":
        cubic_meters = float(input("Enter cubic meters:"))
        print(f"{cubic_meters} cubic meters = {cubic_meters * 35.3147} cubic feet")
     elif choice == "cubic feet to cubic meters":
        cubic_feet = float(input("Enter cubic feet:"))
        print(f"{cubic_feet} cubic feet = {cubic_feet / 35.3147} cubic meters")
     elif choice == "liters to gallons":
        liters = float(input("Enter liters:"))
        print(f"{liters} liters = {liters * 0.264172} gallons")
     elif choice == "gallons to liters":
        gallons = float(input("Enter gallons:"))
        print(f"{gallons} gallons = {gallons / 0.264172} liters")
     elif choice == "back":
        break
     else:
       print("Invalid choice. Try again.")
def main():
 while True:
  print("Unit Convertor")
  print("1. Length \n2. Temperature \n3. Weight \n4. Speed \n5. Volume \n6. Exit")
  selection = input("Choose a category (1-6):")
  if selection == "1":
    length_convertor()
  elif selection == "2":
    temperature_convertor()
  elif selection == "3":
    weight_conversion()
  elif selection == "4":
     speed_conversion()
  elif selection == "5":
     volume_conversion()
  elif selection == "6":
    print("Goodbye!")
    break
  else:
    print("Invalid selection. Try again.")

if __name__ == "__main__":
    main()



        