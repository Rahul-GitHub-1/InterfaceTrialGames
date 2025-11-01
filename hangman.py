import random
def hangman():
    def giveWord(wordStirng):
        newWordList=list()
        for char in wordStirng:
            newWordList.append(char)
        return newWordList
    def guessedChars(guess, word , unfilledWord):
        for i in range(0,len(word)):
            if word[i]==guess:
                unfilledWord[i]=guess
        return unfilledWord         
    def wordChoice(fileName):
        try:
            with open(fileName, "r") as file:
                content = file.readlines()
                return random.choice(content)
        except FileNotFoundError:
            print("File was Coruppted")
    def wrongGuess():
        insult_bank = (
        ("Wrong again, genius!", "You call that a guess?", "Try using your brain next time."),
        ("Epic fail!", "That was embarrassingly bad.", "Are you even trying?"),
        ("Nope. Not even close.", "Guess worse, I dare you.", "You're redefining 'wrong'."),
        ("Oof. That hurt my logic circuits.", "You're making random look smart.", "Please stop guessing like that."),
        ("You're on a roll... downhill.", "That guess was a crime against gaming.", "Even a coin flip would do better.")
        )
        return random.choice(random.choice(insult_bank))
    def rightGuess():
        victory_bank = (
        ("Crrazy guess !", "Suiiiiiiii !", "W guess lil bro !", "Every last of your brain cell is overloaded with brianrot "),
        ("Correctamundo!", "You guessed like a pro!", "Victory is yours!"),
        ("You cracked the code!", "Mastermind alert!", "That was too easy for you."),
        ("Bravo! You crushed it!", "Winning looks good on you!", "You’re a guessing god."),
        ("Score! That’s how it’s done!", "Flawless victory!", "You’re unstoppable!"))
        return random.choice(random.choice(victory_bank))

    fileName= "games.txt"
    wordString=wordChoice(fileName).rstrip().lstrip().lower()
    Word=giveWord(wordString)
    unfilledWord=list()
    for char in wordString:
        unfilledWord.append("_")
    print((f"The game you have to guess has:  {unfilledWord} ({len(unfilledWord)} letters)"))
    lives=6
    while(lives>0 and unfilledWord!=Word):
        guess= input("Guess a character: ")[0]
        if wordString.find(guess)!=-1:
            unfilledWord=guessedChars(guess,wordString,unfilledWord)
            print(rightGuess())
            print(f"The word to guess: {unfilledWord}")
        else : 
            lives-=1
            print(wrongGuess())
            print(f"You have only {lives} chances left")
            print(f"The word to guess: {unfilledWord}")
    if lives>0:
        print("Pretty Great. However, I would call that mere luckkk.")
    else: 
        print("You Lost!!, Never give it a shot ever again!!")
        print(f"The word was '{"".join(Word)}'. Yes, that simple.")

if __name__ == "__main__" :
    print("Guess the Games!!(The words are name of games)")
    hangman()