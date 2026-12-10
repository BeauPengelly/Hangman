import random
import textwrap

Scored = False
Full_Word = False
Wrong_Attempts = 0
Stars = "★★★☆☆"
Score = 0
UA = 0

Words_d1 = [
    "apple", "house", "water", "chair", "table",
    "bread", "plant", "green", "light", "happy",
    "smile", "beach", "cloud", "river", "music",
    "train", "grass", "sleep", "drink", "black",
    "white", "horse", "heart", "phone", "clock",
    "shirt", "paper", "money", "sweet", "dream"
]
Words_d2 = [
    "castle", "forest", "planet", "silver", "garden",
    "window", "pillow", "orange", "yellow", "monkey",
    "rabbit", "summer", "winter", "bridge", "pencil",
    "bottle", "camera", "rocket", "school", "flower",
    "dragon", "market", "pocket", "jungle", "sunset",
    "button", "cheese", "basket", "magnet", "circus"
]
Words_d3 = [
    "journey", "mystery", "lantern", "diamond", "thunder",
    "whisper", "blanket", "monster", "library", "captain",
    "dolphin", "kitchen", "harvest", "freedom", "kingdom",
    "volcano", "chicken", "airport", "ancient", "crystal",
    "traffic", "package", "courage", "compass", "shelter",
    "stadium", "battery", "desert", "machine", "mushroom"
]
Words_d4 = [
    "awkward", "zealous", "cryptic", "phantom", "quartz",
    "rhythm", "oxygen", "mystify", "jukebox", "vortex",
    "zephyr", "puzzled", "knuckle", "sphinx", "jigsaw",
    "cobweb", "exotic", "wizard", "frozen", "squeaky",
    "gazelle", "complex", "subzero", "hyphen", "jackpot",
    "whiskey", "zigzag", "kayak", "cryptogram", "vaccine"
]
Words_d5 = [
    "zygomatic", "quizzical", "juxtapose", "xylophone", "phlegm",
    "mnemonic", "bourgeois", "syzygy", "rhythmic", "zephyrous",
    "schizoid", "jaundice", "quixotic", "ziggurat", "eczema",
    "pneumonia", "knapsack", "wavelength", "cryptology", "vuvuzela",
    "schnitzel", "queueing", "jockeying", "zodiacal", "quarantine",
    "fuchsia", "buckwheat", "lymphatic", "exchequer", "jubilant"
]

def Get_Word(): 
    Valid = False
    while Valid == False:
        try:
            Word = input("\n\n\nEnter a Word: ").strip().lower()
            if not Word.isalpha():
                raise ValueError
            Valid = True
        except ValueError:
            print("""===============================================
ValueError: Please enter a Word
===============================================""")
    return Word

def Grab_Word():
    global Stars
    Valid = False
    while Valid == False:
        try:
            Difficulty = int(input("""Pick The Difficulty:
1.★☆☆☆☆
2.★★☆☆☆
3.★★★☆☆
4.★★★★☆
5.★★★★★
"""))
            if Difficulty == 1:
                if len(Words_d1) == 0:
                    raise IndexError
                Word = random.choice(Words_d1)
                Words_d1.remove(Word)
                Stars = "★☆☆☆☆"
                Valid = True
            elif Difficulty == 2:
                if len(Words_d2) == 0:
                    raise IndexError
                Word = random.choice(Words_d2)
                Words_d2.remove(Word)
                Stars = "★★☆☆☆"
                Valid = True
            elif Difficulty == 3:
                if len(Words_d3) == 0:
                    raise IndexError
                Word = random.choice(Words_d3)
                Words_d3.remove(Word)
                Stars = "★★★☆☆"
                Valid = True
            elif Difficulty == 4:
                if len(Words_d4) == 0:
                    raise IndexError
                Word = random.choice(Words_d4)
                Words_d4.remove(Word)
                Stars = "★★★★☆"
                Valid = True
            elif Difficulty == 5:
                if len(Words_d5) == 0:
                    raise IndexError
                Word = random.choice(Words_d5)
                Words_d5.remove(Word)
                Stars = "★★★★★"
                Valid = True
            else:
                raise ValueError
        except ValueError:
            print("""===============================================
ValueError: Please enter 1-5
===============================================""")
        except IndexError:
            print("""===============================================
Well Done: You have completed all words from this difficulty
===============================================""")
    return Word

def Hungman():
    global UA
    Man = [r"""
 +--+
 |  |
 O  |
    |
    |
    |
=====""",
r"""
 +--+
 |  |
 O  |
 |  |
    |
    |
=====""",
r"""
 +--+
 |  |
 O  |
/|  |
    |
    |
=====""",
r"""
 +--+  
 |  |   
 O  |   
/|\ |  
    |  
    |  
=====""",
r"""
 +--+
 |  |
 O  |
/|\ |
/   |
    |
=====""",
    r"""
 +--+
 |  |
 O  |
/|\ |
/ \ |
    |
====="""]
    print(f"""
\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n
{textwrap.indent(Man[min(UA - 1, 5)], " " * 8)}""")

def Word_Split(Word):
    Letters = list(Word)
    return Letters, Word

def Check_Letter(Letters, Guess, Empty, Last_Guess):
    global Full_Word
    global Wrong_Attempts
    global UA
    Full_Word = False
    Correct = False
    if len(Guess) > 1:
        if Guess == "".join(Letters):
            Empty[:] = Letters
            Correct = True
            Full_Word = True
        else:
            UA += 2
            Wrong_Attempts += 1
            Hungman()
    else:
        for i in range(len(Letters)):
            if Guess == Letters[i]:
                Empty[i] = Guess
                Correct = True  
        if Correct == False:
            Wrong_Attempts += 1
            UA += 1
            Hungman()   
    Last_Guess.append(Guess)
    print(f"""===============================================
{Stars}


Letters: {" ".join(Empty)}""")

def Check_Done(Empty):
    global Scored
    Done = 0
    Finish = False
    for i in range(len(Empty)):
        if Empty[i] == "_":
            Done += 1
    if Done == 0:
        Finish = True
        if Scored == False:
            Calculate_Score(Empty)
            Scored = True
    return Finish

def Check_Lost():
    Lose = False
    if UA >= 6:
        Lose = True
    return Lose
    
           

def Hangman(Letters, Word):
    global UA
    Empty = ["_"] * len(Letters)
    for i in range(50):
        print("\n")
    Last_Guess = []
    print(textwrap.indent(r'''
 +--+
 |  |     
    |   
    | 
    | 
    |  
====='''," " * 8))
    print(f"""===============================================
{Stars}


Letters: {" ".join(Empty)}""")
    Done = False
    while Done == False:
        try:
            Finish = Check_Done(Empty)
            Lose = Check_Lost()
            if Finish == True:
                print(f"""Well Done you did it: Word was {Word.title()}
Score: {Score}""")
                Done = True
            elif Lose == True:
                print(f"""Game Over: Word was {Word.title()}
Score: {Score}""")
                Done = True
            else:
                Guess = input(f"""Guessed: {", ".join(Last_Guess)}

#Words Cost Double Trys
Guess a Letter: """).lower()
                for i in range(len(Last_Guess)):
                    if Last_Guess[i] == Guess:
                        raise SyntaxError
                if not Guess.isalpha():
                    raise ValueError
                Check_Letter(Letters, Guess, Empty, Last_Guess)
        except ValueError:
            print("""===============================================
ValueError: Please enter a Single Letter or Word
===============================================""")
        except SyntaxError:
            print("""===============================================
Cannot Enter the same Letter twice
===============================================""")
             
def Main_Multi():
    global Full_Word
    global Scored
    global Wrong_Attempts
    global UA
    Continue = True
    while Continue == True:
        Scored = False
        Full_Word = False
        Wrong_Attempts = 0
        UA = 0
        Hangman(*Word_Split(Get_Word()))
        Check = False
        while Check == False:
            Choice = input("Would you like to try again?: Y/N: ").title()
            if Choice == "N" or Choice == "No":
                Continue = False
                Check = True
                print("Goodbye")
            elif Choice == "Y" or Choice == "Yes":
                Check = True
                print("New round")
            else:
                print("Invalid Input")    

def Main_Solo():
    global Scored
    global Full_Word
    global Wrong_Attempts
    global UA
    Continue = True
    while Continue == True:
        Scored = False
        Full_Word = False
        Wrong_Attempts = 0
        UA = 0
        Hangman(*Word_Split(Grab_Word()))
        Check = False
        while Check == False:
            Choice = input("Would you like to try again?: Y/N: ").title()
            if Choice == "N" or Choice == "No":
                Continue = False
                Check = True
                print("Goodbye")
            elif Choice == "Y" or Choice == "Yes":
                Check = True
                print("New round")
            else:
                print("Invalid Input")

def Calculate_Score(Empty):
    global Score
    Round_Score = 0
    Base_Points = {
        "★☆☆☆☆": 10,
        "★★☆☆☆": 25,
        "★★★☆☆": 45,
        "★★★★☆": 75,
        "★★★★★": 110
}
    Round_Score += round(Base_Points[Stars] * (0.75 ** Wrong_Attempts))
    if Full_Word == True and Wrong_Attempts < (len(Empty) / 2):
        Round_Score *= 2
    Check = Check_Lost()
    if Check == True:
        Round_Score = 0
    Score += Round_Score
    return Score
            
    

def Menu():
    Valid = False
    while Valid == False:
        try:
            Gamemode = int(input("""GameModes:
1.Solo                              #Play alone and guess varying difficulties of words
OR
2.With a friend                     #Give your friend a word to guess, make sure they look away
"""))
            if Gamemode == 1:
                Main_Solo()
                Valid = True
            elif Gamemode == 2:
                Main_Multi()
                Valid = True
            else:
                print("Invalid input")
        except ValueError:
            print("ValueError: Please Enter 1 OR 2")
            
Menu()
