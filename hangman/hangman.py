import random
words=["python","codealpha","rocket","puzzle","window"]
word=random.choice(words).lower()
guessed=[]
wrong=0
while wrong<6:
    display=" "
    for letter in word:
        if letter in guessed:
            display +=letter+" "
        else:
            display +="_ "
    print("\nWord:",display)
    print("Guesses left:",6-wrong)
    guess=input("Guess a letter: ").lower()
    if len(guess)!=1 or not guess.isalpha():
        print("enter a single letter.")
    elif guess in guessed:
        print("already guessed.")
    else:
        guessed.append(guess)
        if guess in word:
            print("correct!")
        else:
            wrong=wrong+1
            print("incorrect")
    if all(letter in guessed for letter in word):
        print("you win! The word was ",word)
        break
else:
    print("Game over!The word was ",word)
