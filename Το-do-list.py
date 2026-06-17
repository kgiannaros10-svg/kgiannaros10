import json

TODO_FILE = "tasks.json"

def load_tasks():
    try:
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(TODO_FILE, "w") as f:
        json.dump(tasks, f)

def show_tasks(tasks):
    if not tasks:
         print("📭 Δεν υπάρχουν εργασίες.")
    for i , task in enumerate(tasks,1):
        print(f"{i}. {task}")


def main():
    tasks = load_tasks()
    while True:
      print("\n📋 Επιλογές: [1] Προσθήκη [2] Προβολή [3] Διαγραφή [4] Έξοδος")
      choice = input("👉 Τι θέλεις να κάνεις; ")
      
      if choice == "1":
        while True:
         task = input("✏️ Γράψε την εργασία ή πληκτρολόγησε 'πίσω' για να σταματήσεις να προσθέτεις: ")
         if task == "πίσω":
             break
         else:
          tasks.append(task)
          save_tasks(tasks)
      elif choice == "2":
            show_tasks(tasks)
      elif choice == "3":
          if not tasks:
            print("📭 Δεν υπάρχουν εργασίες για διαγραφή.")
            continue
          show_tasks(tasks)
          while True:
              index = input("❌ Ποιο νούμερο να διαγράψω; ή πληκτρολόγησε 'πίσω' για να σταματήσεις να διαγράφεις: ")
              if index == "πίσω":
               break
              else:
                 if not index.isdigit():
                  print("⚠️ Πρέπει να βάλεις αριθμό.")
                  continue
                 index = int(index) - 1
                 if 0 <= index < len(tasks):
                  removed = tasks.pop(index)
                  print(f"🗑️ Διαγράφηκε: {removed}")
                  save_tasks(tasks)
                 else:
                  print("❌ Δεν υπάρχει εργασία με αυτόν τον αριθμό.")
      elif choice == "4":
            print("👋 Έξοδος...")
            break
      else:
            print("⚠️ Μη έγκυρη επιλογή.")

if __name__ == "__main__":
   main()