def identify_animals(noise_str):
    # Mapping noises to animals
    noise_to_animal = {
        "Grr":   "Lion",
        "Rawr":  "Tiger",
        "Ssss":  "Snake",
        "Chirp": "Bird"
    }

    # Split the input into individual noises
    noises = noise_str.split()

    # Translate each noise into the corresponding animal
    animals = [noise_to_animal.get(n, "") for n in noises]

    # Join and print with a space after each animal
    output = " ".join(animal for animal in animals if animal) + " "
    print(output)


if __name__ == "__main__":
    sounds = input().strip()
    identify_animals(sounds)