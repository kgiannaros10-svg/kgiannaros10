import time
import json
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
torch.set_grad_enabled(False)
model_name = "microsoft/phi-2"
tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(model_name, trust_remote_code=True)
_ = model.generate(**tokenizer("Hello", return_tensors="pt").to(model.device))
def generate_mcq(topic, difficulty):
    prompt = (
        f"Write a multiple-choice question about {topic} at a {difficulty} difficulty level.\n"
        "Include four answer options labeled A to D.\n"
        "Clearly indicate the correct answer and provide a brief explanation.\n"
    )

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=150,
        temperature=0.6,
        do_sample=True,
        pad_token_id=tokenizer.eos_token_id
    )
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return response.strip()


def timer(difficulty):
    if difficulty == "Easy":
        start = 30
    elif difficulty == "Medium":
        start = 20
    elif difficulty == "Hard":
        start = 10
    else:
        print("Invalid difficulty level.")
        return

    for i in range(start, 0, -1):  
        print(i)
        time.sleep(1)

    print("⏰ Time's up!")

def update_score(scores, player_name, points):
    if player_name in scores:
        scores[player_name] += points
    else:
        scores[player_name] = points

def show_leaderboard(scores):
    print("\n🏆 Leaderboard 🏆")
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    for rank, (player, score) in enumerate(sorted_scores, start=1):
        print(f"{rank}. {player}: {score} points")

def save_scores(scores, filename="scores.json"):
    with open(filename, "w") as f:
        json.dump(scores, f)

def load_scores(filename="scores.json"):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def main():
    scores = load_scores(filename="scores.json")
    

    while True:
        setting = input("What do you want to do?\n1. Play game\n2. Show leaderboard\n3. Exit\nChoose: ")

        if setting == "1":
            player_count = input("Choose the player count (1/2): ")

            if player_count == "1":
                player_name = input("Enter player name: ")
                topic = input("Enter a topic: ")
                difficulty = input("Choose a difficulty (Easy/Medium/Hard): ")

                full_question = generate_mcq(topic, difficulty)
                print("\n" + full_question)

                timer(difficulty)

                print("\n🔍 Revealing answer and explanation:")


                correct = input("Did the player answer correctly? (y/n): ").lower()
                points = 10 if correct == "y" else 0
                update_score(scores, player_name, points)
                save_scores(scores, filename="scores.json")

            elif player_count == "2":
                for round_num in range(1, 4):  # You can change the number of rounds
                    for player_num in [1, 2]:
                        print(f"\n🎮 Round {round_num} - Player {player_num}'s turn")
                        player_name = input("Enter player name: ")
                        topic = input("Enter a topic: ")
                        difficulty = input("Choose a difficulty (Easy/Medium/Hard): ")
                        full_question = generate_mcq(topic, difficulty)
                        print("\n" + full_question)

                        timer(difficulty)

                        print("\n🔍 Revealing answer and explanation:")

                        
                        correct = input("Did the player answer correctly? (y/n): ").lower()
                        points = 10 if correct == "y" else 0
                        update_score(scores, player_name, points)
                        save_scores(scores, filename="scores.json")

            else:
                print("Invalid player count. Please choose 1 or 2.")

        elif setting == "2":
            show_leaderboard(scores)

        elif setting == "3":
            print("👋 Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")



if __name__== "__main__":
    main()
