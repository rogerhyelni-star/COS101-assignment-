odictionary = {
"bura": {
        "Lekwa": "enter",
        "Mbiryà": "pinch",
        "delemtà": "sell",
        "Yari": "millet",
        "Ptsà": "roast",
        "Wùtà": "see",
        "Wùlfù": "seed",
        "Tsawa": "lock",
        "Mbersa": "believe",
        "Shara": "unroll",
        "Pwàra": "accompany",
        "Peremtà": "bathe",
        "Ntemta": "pay",
        "Ndàtà": "cook",
        "Mbàl": "beer",
        "Kwahà": "scratch",
        "Kumshi": "laugh",
        "Kwasuku": "market",
        "Dùwàri": "hide",
        "Kuhyi": "king"
    }
"hausa": {
    "Yaro": "boy",
    "Yarinya": "girl",
    "Namiji": "man",
    "Mace": "woman",
    "Rana": "day",
    "Dare": "night",
    "Wata": "month",
    "Shekara": "year",
    "Sama": "sky",
    "Kasa": "ground",
    "Dutse": "stone",
    "Dutse": "rock",
    "Dare": "darkness",
    "Hanya": "road",
    "Kofa": "door",
    "Taga": "window",
    "Wuka": "knife",
    "Cokali": "spoon",
    "Kwano": "bowl",
    "Gishiri": "salt"
}
    "yoruba": {
        "Bawo": "hello",
        "E kaaro": "good morning",
        "E se": "thank you",
        "Jowo": "please",
        "Omi": "water",
        "Ounje": "food",
        "Ile": "house",
        "Ile-iwe": "school",
        "Iwe": "book",
        "Ore": "friend",
        "Ife": "love",
        "Iya": "mother",
        "Baba": "father",
        "Omo": "child",
        "Oorun": "sun",
        "Osupa": "moon",
        "Ina": "fire",
        "Igi": "tree",
        "Wa": "come",
        "Lo": "go"
    }
"igbo": {
    "Kedu": "how are you",
    "Ka ọ dị": "goodbye",
    "Ndo": "sorry",
    "Ee": "yes",
    "Mba": "no",
    "Echi": "tomorrow",
    "Taa": "today",
    "Ụnyaahụ": "yesterday",
    "Ego": "money",
    "Ahịa": "market",
    "Ụgbọala": "car",
    "Ụzọ": "road",
    "Ugbo": "farm",
    "Azụ": "fish",
    "Anụ": "meat",
    "Nnụnụ": "bird",
    "Nkịta": "dog",
    "Pusi": "cat",
    "Uwe": "clothes",
    "Akpụkpọ ụkwụ": "shoes"
}
"tiv": {
    "Aôndo": "God",
    "Mngu": "water",
    "Ishima": "heart",
    "Tar": "land",
    "Utyo": "food",
    "Or": "friend",
    "Wan": "child",
    "Ter": "father",
    "Mama": "mother",
    "Kwase": "woman",
    "Ortar": "man",
    "Ikyav": "seed",
    "Ikyume": "strength",
    "Mhemba": "people",
    "Ior": "person",
    "Aondo": "sky",
    "Iyuhe": "sun",
    "Ikyondo": "moon",
    "Usha": "house",
    "Tor": "king"
  }
}
# MAIN PROGRAM

while True:

    print("\n===== MULTILINGUAL DICTIONARY =====")

    print("1. bura")
    print("2. hausa")
    print("3. yoruba")
    print("4. Igbo")
    print("5. Spanish")

    print("6. Exit")

    choice = input("\nChoose a language: ").strip().lower()

    # LANGUAGE SELECTION

    languages = {
        "1": "hausa",
        "2": "yoruba",
        "3": "igbo",
        "4": "french",
        "5": "spanish"
    }

    if choice == "6" or choice == "exit":
        print("Thank you for using the dictionary!")
        break

    if choice not in languages and choice not in dictionary:
        print("Sorry, that language is not available.")
        print("Please try another language.")
        continue

    if choice in languages:
        selected_language = languages[choice]
    else:
        selected_language = choice

    print("\nYou selected:", selected_language.upper())

    # WORD SEARCH

    while True:

        word = input("\nEnter a word (or 'back' to change language): ").strip().lower()

        if word == "back":
            break

        if word in dictionary[selected_language]:

            print("Meaning:", dictionary[selected_language][word])

        else:

            print("Word not found. Try another word.")
