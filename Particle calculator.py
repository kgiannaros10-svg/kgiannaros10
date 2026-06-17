def calculate_particles_of_element():
  while True:
   mass_num = int(input("Enter the mass number of the element:"))
   atom_num = int(input("Enter the atomic number of the element:"))
   if atom_num > mass_num:
    print("Atomic number cannot be greater than mass number. \nPlease enter valid atomic and mass numbers")
    continue
   print(f"The number of each particle for the neutral element is: \nProtons: {atom_num} \nNetrons: {mass_num - atom_num} \nElectrons: {atom_num}")
   again = input("Do you want to calculate another neutral element? (yes/no): ").lower().strip()
   if again != "yes":
    break

def calculate_particles_of_important_elements():
 while True:
  elements = {
    "Hydrogen": {"Atomic Number": 1, "Mass Number": 1},
    "Carbon": {"Atomic Number": 6, "Mass Number": 12},
    "Nitrogen": {"Atomic Number": 7, "Mass Number": 14},
    "Oxygen": {"Atomic Number": 8, "Mass Number": 16},
    "Sodium": {"Atomic Number": 11, "Mass Number": 23},
    "Magnesium": {"Atomic Number": 12, "Mass Number": 24},
    "Aluminum": {"Atomic Number": 13, "Mass Number": 27},
    "Iron": {"Atomic Number": 26, "Mass Number": 56},
    "Copper": {"Atomic Number": 29, "Mass Number": 63},
    "Silver": {"Atomic Number": 47, "Mass Number": 108},
    "Gold": {"Atomic Number": 79, "Mass Number": 197},
    "Uranium": {"Atomic Number": 92, "Mass Number": 238}
  }
  chosen_element = input("Choose your desired element:").strip().capitalize()
  if chosen_element in elements:
   element_data = elements.get(chosen_element , "Element not found")
   print(f"{chosen_element}: Protons = {element_data['Atomic Number']}, Neutrons = {element_data['Mass Number'] - element_data['Atomic Number']}, Electrons = {element_data['Atomic Number']}")
  else:
   print("Sorry, that element is not in the list.")
  again = input("Do you want to check another element? (yes/no): ").lower().strip()
  if again != "yes":
   break



def calculate_particles_of_ions():
 while True:
  mass_num = int(input("Enter the mass number of the eleement:"))
  atom_num = int(input("Enter the atomic number of the element:"))
  if atom_num > mass_num:
   print("Atomic number cannot be greater than mass number. \nPlease enter valid atomic and mass numbers")
   continue
  charge = int(input("Enter the charge of the ion:"))
  if charge > 0:
   print(f"The number of each particle for the posivitely charged ion is: \nProtons: {atom_num} \nNeutrons: {mass_num - atom_num} \nElectrons: {atom_num - charge}")
  elif charge < 0:
   print(f"The number of each particle for the negatively charged ion is: \nProtons: {atom_num} \nNeutrons: {mass_num - atom_num} \nElectrons: {atom_num + charge}")
  else:
   print("Please go back and choose from the other 2 categories.")
  again = input("Do you want to calculate another ion? (yes/no): ").lower().strip()
  if again != "yes":
    break



def main():
 while True:
  choose_category = input("Choose a category of element calculation: (basic calculation/specific element/ions) or type 'back' to exit the program:").lower().strip()
  if choose_category == "basic calculation":
   calculate_particles_of_element()
  elif choose_category == "specific element":
   calculate_particles_of_important_elements()
  elif choose_category == "ions":
   calculate_particles_of_ions()
  elif choose_category == "back":
   print("Exiting the program.Goodbye!")
   break
  else:
   print("Invalid choice. Please try again.")


if __name__ == "__main__":
 main()

