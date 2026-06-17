import json
def add_info(contacts):

    while True:
        choise = input("Enter 'proceed' to add contact or 'back' to exit").lower().strip()
        if choise == "back":
            break
        elif choise == "proceed":
          name = input("Name: ").strip()
          phone = input("Phone: ").strip()
          email = input("Email: ").strip()
          address = input("Address: ").strip()

          contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }

          contacts.append(contact)
          print("✅ Contact added!\n")
        else:
            print("⚠️ Invalid input. Please type 'proceed' or 'back'.")

    '''
    print("\n📋 All Contacts:")
    for c in contacts:
        print(f"{c['name']} | {c['phone']} | {c['email']} | {c['address']}")
    '''
def search_for_contact(contacts):
    while True:
       search = input("Enter the contacts name or type 'back' if you dont want to seach for more contacts:").lower().strip()
       if search == "back":    
        print("goodbye!")
        break
       match_found = False
       for contact in contacts:
          if contact["name"].lower() == search:
             match_found = True
             print("📇 Contact Found:")
             print(f"Name: {contact['name']}")
             print(f"Phone: {contact['phone']}")
             print(f"Email: {contact['email']}")
             print(f"Address: {contact['address']}")
             print("-" * 30)
       if not match_found:
            print("❌ This contact doesn't exist.")

         
def delete_contacts(contacts):
   while True:
      search = input("Enter the contacts name of type 'back' if you want to stop  deleting:").lower().strip()
      num_deleted_contacts = 0
      if search == "back":    
        print("goodbye!")
        break
      else:
        match_found = False
        for contact in contacts[:]:
          if contact["name"].lower() == search:
             match_found = True
             confirm = input(f"Are you sure you want to delete {contact['name']}? (yes/no): ").lower().strip()
             if confirm == "yes":
              contacts.remove(contact)
              print("🗑️ Contact deleted.")
              num_deleted_contacts += 1
             elif confirm == "no":
                print("Not deleting.")
                
             
        if not match_found:
            print("❌ This contact doesn't exist.")
        else:
           print(f"✅ Total contacts deleted: {num_deleted_contacts}")



def list_all_contacts(contacts):
   if not contacts:
    print("No contacts found.")
    return
   print("\n📋 All Contacts:")
   for i, c in enumerate(contacts, start=1):
    print(f"{i}. {c['name']} | {c['phone']} | {c['email']} | {c['address']}")
   


def update_contacts(contacts):
    while True:
        search = input("Enter the contact's name or type 'back' to stop updating: ").lower().strip()
        if search == "back":
            print("Goodbye!")
            break

        match_found = False
        for i, contact in enumerate(contacts):
            if contact["name"].lower() == search:
                match_found = True
                print("📇 Current Info:")
                print(f"Name: {contact['name']}")
                print(f"Phone: {contact['phone']}")
                print(f"Email: {contact['email']}")
                print(f"Address: {contact['address']}")
                print("-" * 30)

                name = input("New Name (or press Enter to keep current): ").strip()
                phone = input("New Phone (or press Enter to keep current): ").strip()
                email = input("New Email (or press Enter to keep current): ").strip()
                address = input("New Address (or press Enter to keep current): ").strip()
                if name:
                    contacts[i]["name"] = name
                if phone:
                    contacts[i]["phone"] = phone
                if email:
                    contacts[i]["email"] = email
                if address:
                    contacts[i]["address"] = address

                print("✅ Contact updated!\n")

        if not match_found:
            print("❌ This contact doesn't exist.")


def save_contacts_to_file(contacts, filename="contacts.json"):
    with open(filename, "w") as file:
        json.dump(contacts, file, indent=4)
    print("💾 Contacts saved successfully.")




def load_contacts_from_file(filename="contacts.json"):
    try:
        with open(filename, "r") as file:
            contacts = json.load(file)
        print("📂 Contacts loaded successfully.")
        return contacts
    except FileNotFoundError:
        print("⚠️ No saved contacts found. Starting fresh.")
        return []
    



def main():
   contacts = load_contacts_from_file("contacts.json")  
   while True:
      actions = input("What do you want to do with the contacts (add contact/list all contacts/update contacts/delete contacts/search for contact) or type 'back' to exit:").lower().strip()
      if actions == "add contact":
         add_info(contacts)
         save_contacts_to_file(contacts)
      elif actions == "list all contacts":
         list_all_contacts(contacts)
      elif actions == "update contacts":
         update_contacts(contacts)
         save_contacts_to_file(contacts)
      elif actions == "delete contacts":
         delete_contacts(contacts)
         save_contacts_to_file(contacts)
      elif  actions == "search for contact":
         search_for_contact(contacts)
      elif actions == "back":
         print("Goodbye!")
         break
      else:
         print("Please pick one of the options.")


    
if __name__ == "__main__":
   main()