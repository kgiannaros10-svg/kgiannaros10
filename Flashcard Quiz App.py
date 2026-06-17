import random 
def math_flashcards():
    while True:
     choose = input("Type 'pre-build' for pre-build flash cards or type 'make' to make your own else type 'back' to stop: ").lower().strip()
     if choose == 'pre-build':
      math_flashcards = {
       "What is 7 × 8?": "56",
       "What is the square root of 144?": "12",
       "What is 15% of 200?": "30",
       "What is the value of π (approx)?": "3.14",
       "What is 9²?": "81"
    }
      score = 0 
      questions = list(math_flashcards.items())
      random.shuffle(questions)
      for question, answer in questions:
        user_answer = input(f"{question}: ").lower().strip()
        if user_answer == answer:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong. The correct answer is: {answer}")
      print(f"\n🏁 Final Score: {score}/{len(questions)}")
     elif choose == 'make':
      custom_flashcards = []
      while True:
        question = input("Enter your question (or type 'done' to finish): ").strip()
        if question.lower() == 'done':
           break
        answer = input("Enter answer: ").strip()
        custom_flashcards.append((question,answer))
        print("✅ Flashcard added!\n")
      score = 0 
      random.shuffle(custom_flashcards)
      for question, answer in custom_flashcards:
          user_answer = input(f"{question}: ").lower().strip()
          if user_answer == answer.lower():
            print("✅ Correct!")
            score += 1
          else:
            print(f"❌ Wrong. The correct answer is: {answer}")
     elif choose == 'back':
       break
     else:
            print("⚠️ Invalid input. Please type 'pre-build', 'make', or 'back'.")

def vocab_flashcards():
    while True:
     choose = input("Type 'pre-build' for pre-build flash cards or type 'make' to make your own else type 'back' to stop: ").lower().strip()
     if choose == 'pre-build':
      vocab_flashcards = {
       "Ephemeral": "lasting a very short time",
       "Ubiquitous": "present, appearing, or found everywhere",
       "Cacophony": "a harsh, discordant mixture of sounds",
       "Eloquent": "fluent or persuasive in speaking or writing",
       "Ambiguous": "open to more than one interpretation"
    }
      score = 0 
      questions = list(vocab_flashcards.items())
      random.shuffle(questions)
      for question, answer in questions:
        user_answer = input(f"{question}: ").lower().strip()
        if user_answer == answer:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong. The correct answer is: {answer}")
      print(f"\n🏁 Final Score: {score}/{len(questions)}")
     elif choose == 'make':
      custom_flashcards = []
      while True:
        question = input("Enter your question (or type 'done' to finish): ").strip()
        if question.lower() == 'done':
           break
        answer = input("Enter answer: ").strip()
        custom_flashcards.append((question,answer))
        print("✅ Flashcard added!\n")
      score = 0 
      random.shuffle(custom_flashcards)
      for question, answer in custom_flashcards:
          user_answer = input(f"{question}: ").lower().strip()
          if user_answer == answer.lower():
            print("✅ Correct!")
            score += 1
          else:
            print(f"❌ Wrong. The correct answer is: {answer}")
     elif choose == 'back':
       break
     else:
            print("⚠️ Invalid input. Please type 'pre-build', 'make', or 'back'.")



def chem_flashcards():
    while True:
     choose = input("Type 'pre-build' for pre-build flash cards or type 'make' to make your own else type 'back' to stop: ").lower().strip()
     if choose == 'pre-build':
      chem_flashcards = {
      "H₂O is the chemical formula for": "Water",
      "Atomic number of Carbon": "6",
      "NaCl is commonly known as": "Salt",
      "pH of a neutral solution": "7",
      "Element with symbol 'Fe'": "Iron"
    }
      score = 0 
      questions = list(chem_flashcards.items())
      random.shuffle(questions)
      for question, answer in questions:
        user_answer = input(f"{question}: ").lower().strip()
        if user_answer == answer:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong. The correct answer is: {answer}")
      print(f"\n🏁 Final Score: {score}/{len(questions)}")
     elif choose == 'make':
      custom_flashcards = []
      while True:
        question = input("Enter your question (or type 'done' to finish): ").strip()
        if question.lower() == 'done':
           break
        answer = input("Enter answer: ").strip()
        custom_flashcards.append((question,answer))
        print("✅ Flashcard added!\n")
      score = 0 
      random.shuffle(custom_flashcards)
      for question, answer in custom_flashcards:
          user_answer = input(f"{question}: ").lower().strip()
          if user_answer == answer.lower():
            print("✅ Correct!")
            score += 1
          else:
            print(f"❌ Wrong. The correct answer is: {answer}")
     elif choose == 'back':
       break
     else:
            print("⚠️ Invalid input. Please type 'pre-build', 'make', or 'back'.")

def geo_flashcards():
    while True:
     choose = input("Type 'pre-build' for pre-build flash cards or type 'make' to make your own else type 'back' to stop: ").lower().strip()
     if choose == 'pre-build':
      geo_flashcards = {
      "Capital of Japan": "Tokyo",
      "Longest river in the world": "Nile",
      "Largest desert on Earth": "Antarctica",
      "Country with the most time zones": "France",
      "Tallest mountain in the world": "Mount Everest"
      }
      score = 0 
      questions = list(geo_flashcards.items())
      random.shuffle(questions)
      for question, answer in questions:
        user_answer = input(f"{question}: ").lower().strip()
        if user_answer == answer:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong. The correct answer is: {answer}")
      print(f"\n🏁 Final Score: {score}/{len(questions)}")
     elif choose == 'make':
      custom_flashcards = []
      while True:
        question = input("Enter your question (or type 'done' to finish): ").strip()
        if question.lower() == 'done':
           break
        answer = input("Enter answer: ").strip()
        custom_flashcards.append((question,answer))
        print("✅ Flashcard added!\n")
      score = 0 
      random.shuffle(custom_flashcards)
      for question, answer in custom_flashcards:
          user_answer = input(f"{question}: ").lower().strip()
          if user_answer == answer.lower():
            print("✅ Correct!")
            score += 1
          else:
            print(f"❌ Wrong. The correct answer is: {answer}")
     elif choose == 'back':
       break
     else:
            print("⚠️ Invalid input. Please type 'pre-build', 'make', or 'back'.")


def physics_flashcards():
    while True:
     choose = input("Type 'pre-build' for pre-build flash cards or type 'make' to make your own else type 'back' to stop: ").lower().strip()
     if choose == 'pre-build':
      physics_flashcards = {
       "Unit of force": "Newton",
       "Speed of light in vacuum (m/s)": "299792458",
       "Law stating F = ma": "Newton's Second Law",
       "Energy stored in a stretched spring": "Elastic potential energy",
       "Instrument used to measure voltage": "Voltmeter"
      }
      score = 0 
      questions = list(physics_flashcards.items())
      random.shuffle(questions)
      for question, answer in questions:
        user_answer = input(f"{question}: ").lower().strip()
        if user_answer == answer:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong. The correct answer is: {answer}")
      print(f"\n🏁 Final Score: {score}/{len(questions)}")
     elif choose == 'make':
      custom_flashcards = []
      while True:
        question = input("Enter your question (or type 'done' to finish): ").strip()
        if question.lower() == 'done':
           break
        answer = input("Enter answer: ").strip()
        custom_flashcards.append((question,answer))
        print("✅ Flashcard added!\n")
      score = 0 
      random.shuffle(custom_flashcards)
      for question, answer in custom_flashcards:
          user_answer = input(f"{question}: ").lower().strip()
          if user_answer == answer.lower():
            print("✅ Correct!")
            score += 1
          else:
            print(f"❌ Wrong. The correct answer is: {answer}")
     elif choose == 'back':
       break
     else:
            print("⚠️ Invalid input. Please type 'pre-build', 'make', or 'back'.")


def main():
   while True:
    flashcard_choose = input("Which type of flashcards do you want (math flashcards/vocab flashcards/geography flashcards/chem flashcards/physics flashcards) or type 'back' to exit: ").lower().strip()
    if flashcard_choose == "math flashcards":
      math_flashcards()
    elif flashcard_choose == "vocab flashcards":
      vocab_flashcards()
    elif flashcard_choose == "geography flashcards":
      geo_flashcards()
    elif flashcard_choose == "chem flashcards":
      chem_flashcards()
    elif flashcard_choose == "physics flashcards":
       physics_flashcards()
    elif flashcard_choose == "back":
       print("Goodbye!")
       break
    else:
        print("⚠️ Invalid input. Please type a vaid flashcard category  or 'back'.")



if __name__ == "__main__":
    main()
