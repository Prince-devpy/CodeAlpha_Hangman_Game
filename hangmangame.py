import random 
words = ["python", "hangman", "computer", "program", "java"]
name = input("What is your name?")
print(f"Hello, {name} It is time to play HamgMan")
print("Start Guessing...")
word = random.choice(words)
total_chances = 6
guessed_word = "-"*len(word)
used_letter = []
print(f"word has {len(word)} letters.you have {total_chances} chances.")
while total_chances != 0:
    print(guessed_word)
    letter = input("guess a letter: ").lower()
    if letter in used_letter:
        print("Already used!")
        continue
    used_letter.append(letter)
    if letter in word:
        new_guessed = list(guessed_word)
        for index in range(len(word)):
            if word[index] == letter:
                new_guessed[index] = letter
        guessed_word = "".join(new_guessed)
        print(f"correct ! '{letter}' is in the word")
        print("Current word:"," ".join(guessed_word))
        if guessed_word == word:
            print("congratulation you won!")
            break
    else:
        total_chances -= 1
        print("Incorrect guess")
        print("The remaining chances are: ",total_chances)
if total_chances == 0:
    print(f"Game over {name}!")                
    print("you lose")                
    print("All the chances are exhausted")
    print("the correct word is", word)