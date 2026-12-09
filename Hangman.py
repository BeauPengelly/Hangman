UA = 0

def Get_Word(): 
    Valid = False
    while Valid == False:
        try:
            Word = input("Enter a Word: ").lower()
            if not Word.isalpha():
                raise ValueError
            Valid = True
        except ValueError:
            print("""===============================================
ValueError: Please enter a Word
===============================================""")
    return Word

def Hungman():
    global UA
    Man = [r'''
 +--+
 |  |     
    |   
    | 
    | 
    |  
=====''',
r"""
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
    print(Man[UA])
    UA = UA + 1

def Word_Split(Word):
    Letters = list(Word)
    return Letters, Word

def Check_Letter(Letters, Guess, Empty):
    Correct = False
    for i in range(len(Letters)):
        if Guess == Letters[i]:
            Empty[i] = Guess
            Correct = True
    if Correct == False:
        Hungman()            
    print(f"""===============================================

Letters: {Empty}""")

def Check_Done(Empty):
    Done = 0
    Finish = False
    for i in range(len(Empty)):
        if Empty[i] == "_":
            Done += 1
    if Done == 0:
        Finish = True
    return Finish

def Check_Lost():
    Lose = False
    if UA >= 6:
        Lose = True
    return Lose
    
           

def Hangman(Letters, Word):
    for i in range(len(Letters)+ 1):
        Empty = ["_"] * i
    for i in range(50):
        print("\n")
    Last_Guess = "None"
    print(Empty)
    Done = False
    while Done == False:
        try:
            Finish = Check_Done(Empty)
            Lose = Check_Lost()
            if Finish == True:
                print(f"Well Done you did it: Word was {Word.title()} ")
                Done = True
            elif Lose == True:
                print(f"Game Over: Word was {Word.title()}")
                Done = True
            else:
                Guess = input("Guess a Letter: ").lower()
                if Guess == Last_Guess:
                    raise SyntaxError
                Last_Guess = Guess
                if not Guess.isalpha() or len(Guess) != 1:
                    raise ValueError
                Check_Letter(Letters, Guess, Empty)
        except ValueError:
            print("""===============================================
ValueError: Please enter a Single Letter
===============================================""")
        except SyntaxError:
            print("""===============================================
Cannot Enter the same Letter twice
===============================================""")
            
    
    
    
    

def Main():
    Hangman(*Word_Split(Get_Word()))

Main()

