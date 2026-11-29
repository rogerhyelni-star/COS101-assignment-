Dictionary = {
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
    },

# Igala Language Dictionary

"igala":{
    "Olo-du-du": "Good morning",
    "Ọlọ'rọka": "Good afternoon",
    "Ọla'nẹ": "Good evening",
    "Nago": "Thank you",
    "Awẹle": "How are you?",
    "Atah": "Father",
    "Iye": "Mother",
    "Ọma": "Child",
    "Onuku": "Friend",
    "Ọkọ": "Husband",
    "Ọya": "Wife",
    "Uchu": "Yam",
    "Ẹgwa": "Beans",
    "Akpa": "Maize",
    "Ochikapa": "Rice",
    "Alemu": "Orange",
    "Ọgede": "Banana",
    "Ookaa": "One",
    "Eji": "Two",
    "Ẹta": "Three",
    "Ẹlẹ": "Four",
    "Ẹlu": "Five",
    "Ọlalẹ": "Welcome",
    "Abacha": "Cassava",
    "Ch'ẹgbatugba": "Goodbye"
},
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
    },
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
},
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

    print("1. Bura")
    print("2. Igala")
    print("3. Yoruba")
    print("4. Igbo")
    print("5. Tiv")

    print("6. Exit")

    choice = input("\nChoose a language: ").strip().lower()

    # LANGUAGE SELECTION

    languages = {
        "1": "Bura",
        "2": "Igala",
        "3": "Yoruba",
        "4": "Igbo",
        "5": "Tiv"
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
