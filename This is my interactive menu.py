#FINALS PROJECT - PYTHON INTERACTIVE MENU PROGRAM 

#I used some of my activities and code challege
#I created new examples


import os


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress Enter to continue...")


#MAIN MENU
def main():
    while True:
        clear_screen()
        print("\n====================================")
        print("||            MAIN MENU           ||")
        print("====================================")
        print("1. PRINT STATEMENTS")
        print("2. VARIABLES")
        print("3. OPERATORS")
        print("4. CONDITIONS")
        print("5. LOOPS")
        print("6. LISTS")
        print("7. FUNCTIONS")
        print("0. EXIT")
        print("====================================")
        choice = input("Choose a topic ---> ")

        if choice == "1":
            print_program()
        elif choice == "2":
            variables_program()
        elif choice == "3":
            operators_program()
        elif choice == "4":
            conditions_program()
        elif choice == "5":
            loops_program()
        elif choice == "6":
            lists_program()
        elif choice == "7":
            functions_program()
        elif choice == "0":
            print("Thank you for using my program. Ciao!")
            print("\n\n\n")
            break
        else:
            print("Invalid choice. Please pick 0-7.")
            pause()



def get_number(message):
    #will continue if a non number from 1 to 8 is entered
    while True:
        value = input(message)
        if value.isdigit():
            return int(value)
        print("Invalid input. Numbers 0-7 only.")


#1. PRINT STATEMENTS
def print_program():
    while True:
        clear_screen()
        print("\n======= PRINT STATEMENTS =======")
        print("1. Print a statement")
        print("2. Escape Sequences")
        print("3. Print With Variables")
        print("4. Back To Menu")
        choice = input("Choice ---> ")

        if choice == "1":
            print("\n--- PRINT A STATEMENT ---")
            print("The print() function displays text or values on the screen.")
            print("\nExample:")
            print("print('Hello World')")
            print("\nOutput:")
            print("Hello World")

        elif choice == "2":
            print("\n--- ESCAPE SEQUENCE ---")
            print("Escape sequences modify the behaviour of a linear formatted string.")
            print("\nExamples:")
            print(r"\n - Creates a new line")
            print(r"\t - Adds a tab space")
            print(r"\" - insert double quotation")
            print(r"\\ - Displays a backslash")
            print(r"\r - carriage return/ deprecated (obsolete)")
            print(r"\b - back space")
            print("\nExample code:")
            print(r"print(Lewis Hamilton is a Formula 1 world\b\b\b\b\b champion \n\t\r\the has won 7 times in his ongoing 20-year career, \n\tHe has a total of \"106\" race wins and \\207 podium finishes)")
            print("\n Output: ")
            print("Lewis Hamilton is a Formula 1 world\b\b\b\b\b champion \n\t\r\the has won 7 times in his ongoing 20-year career, \n\tHe has a total of \"106\" race wins and \\207 podium finishes")

        elif choice == "3":
            print("\n--- PRINT WITH VARIABLES ---")
            print("Variables can be displayed using the print() function.")
            print("\nExample:")
            print("name = 'Peter'")
            print("age = 22")
            print("print(name, age)")
            print("\nOutput:")
            print("Peter 22")

        elif choice == "4":
            break
        else:
            print("Invalid choice! Please make sre your number is ranging 1-4 only")
        pause()


#2, VARIABLES
def variables_program():
    while True:
        clear_screen()
        print("\n======= VARIABLES =======")
        print("1. String")
        print("2. Integer and Float")
        print("3. Boolean")
        print("4. Fixed or Everchanging")
        print("5. Back To Menu")
        choice = input("Choice ---> ")

        if choice == "1":
            print("\n--- STRING ---")
            print("A string is a data type used to store text.")
            print("\nExample:")
            print("name = 'Peter'")
            print("print(name)")
            print("\nOutput: Peter")

        elif choice == "2":
            print("\n--- FLOAT AND INTEGER ---")
            print("Integer: Stores whole numbers.")
            print("Float: Stores decimal numbers.")
            print("\nExample:")
            print("age = 22")
            print("height = 1.75")
            print("print(age)")
            print("print(height)")

        elif choice == "3":
            print("\n--- BOOLEAN ---")
            print("Boolean stores only two possible values:")
            print("True or False")
            print("\nExample:")
            print("is_yearner = True")
            print("print(is_yearner)")
            print("\nOutput: True")

        elif choice == "4":
            print("\n--- FIXED or EVER CHANGING ---")
            print("Fixed: Stores values already assigned in the program. \nEver Changing: Stores values entered by the user during program execution.")
            print("\nExample: \nTHIS IS STATIC OR FIXED")
            print('name_s = "Peter Parker" \nage_s = "22")')
            print('\nprint("Hello, my name is", name_s, "and I am ", age_s, "years old")')
            print("")
            print('THIS IS DYNAMIC OR EVER CHANGING \nname_d = input("What is your name ? --> ") \nage_d = int(input("How old are you? ---> "))')
            print('\nprint("Hello, my name is", name_d, "and I am ", age_d, "years old")')
            print("\nOutput: ")
            print("THIS IS STATIC \n Hello, my name is Peter Parker and I am  22 years old")
            print("\nTHIS IS DYNAMIC")
            name_d = input("What is your name ? --> ")
            while True:
                age_d = input("How old are you? ---> ")
                if age_d.isdigit():
                    age_d = int(age_d)
                    break
                print("Please enter a whole number.")
            print("Hello, my name is", name_d, "and I am ", age_d, "years old")


        elif choice == "5":
            break
        else:
            print("Invalid choice! Please make sre your number is ranging 1-4 only")
        pause()


#3. OPERATORS
def operators_program():
    while True:
        clear_screen()
        print("\n======= OPERATORS =======")
        print("1. Arithmetic")
        print("2. Logical")
        print("3. Comparison")
        print("4. Back To Menu")
        choice = input("Choice ---> ")

        if choice == "1":
            print(" ")
            print("ARITHMETIC OPERATORS ---")
            print("Just math it performs what's supposed to do. \n example: .")
            print("+ Addition")
            print("- Subtraction")
            print("* Multiplication")
            print("/ Division")
            print("% Modulus")
            print("// Floor Division")
            print("** Exponentiation")
            print(" ")
            print("Example: \na = 11 \nb = 7 sum = a + b \ndiff = a - b \nmultiply = a * b \ndivide = a / b \nmodulus = a % b \nexponent = a ** b \nfloor_div = a // b")
            print('\nprint("The sum of",a," +", b," is",sum) \nprint("The difference of",a," -", b," is",diff) \nprint("The product of",a," x", b," is",multiply) \nprint("The quotient of",a," /", b," is",divide) \nprint("The remainder of",a," %", b," is",modulus) \nprint("The exponent of",a," **", b," is",exponent) \nprint("The floor division of",a," //", b," is",floor_div)')
            print(" ")
            print("Output: \nThe sum of 11  + 7  is 18 \nThe difference of 11  - 7  is 4 \nThe product of 11  x 7  is 77 \nThe quotient of 11  / 7  is 1.5714285714285714 \nThe remainder of 11  % 7  is 4 \nThe exponent of 11  ** 7  is 19487171 \nThe floor division of 11  // 7  is 1")

        elif choice == "2":
            print("\n--- LOGICAL OPERATORS ---")
            print("Used to combine or reverse conditions.")
            print("\nAND - True if both conditions are True.")
            print("OR  - True if at least one is True.")
            print("NOT - Reverses the Boolean value.")
            print("\nExample:")
            print("print(5 > 2 and 10 > 5)")
            print("Output: True")

        elif choice == "3":
            print("\n--- COMPARISON OPERATORS ---")
            print("Used to compare two values.")
            print("\n== Equal to")
            print("!= Not equal to")
            print(">  Greater than")
            print("<  Less than")
            print(">= Greater than or equal to")
            print("<= Less than or equal to")
            print("\nExample: print(10 > 5)")
            print("Output: True")

        elif choice == "4":
            break
        else:
            print("Invalid choice! Please make sre your number is ranging 1-4 only")
        pause()
#4. CONDITIONS 
def conditions_program():
    while True:
        clear_screen()
        print("\n======= CONDITIONS =======")
        print("1. If")
        print("2. Elif")
        print("3. Else")
        print("4. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            print("\n--- IF STATEMENT ---")
            print("Executes a block of code if a condition is True.")
            print("\nExample:")
            print('username = "sushimegumi"')
            print("if username = sushimegumi:")
            print('    print("Correct username ")')
            print("\nOutput:\ncorrect username")

        elif choice == "2":
            print("\n--- ELIF STATEMENT ---")
            print("Means 'else if'.")
            print("Checks another condition if the previous one is False.")
            print("\nExample:")
            print("grade = 85")
            print("if grade >= 75:")
            print("    print('Passed')")
            print("elif grade <= 74:")
            print("    print('Failed')")
            print("\nOutput: Passed")

        elif choice == "3":
            print("\n--- ELSE STATEMENT ---")
            print("Executes when all previous conditions are False.")
            print("\nExample:")
            print("\nstars = 41")
            print("if stars >= 100:")
            print('    print("Mythical Immortal")')
            print("elif stars >= 50:")
            print('    print("Mythical Glory")')
            print("elif stars >= 25:")
            print('    print("Mythical Honor")')
            print("else:")
            print('    print("Mythic")')
            print("\nOutput:\nMythical Honor")
            
        elif choice == "4":
            break
        else:
            print("Invalid choice! Please make sre your number is ranging 1-4 only")
        pause()



#5. LOOPS 
def loops_program():
    while True:
        clear_screen()
        print("\n======= LOOPS =======")
        print("1. For Loop")
        print("2. While Loop")
        print("3. Break Statement")
        print("4. Continue Statement")
        print("5. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            print("\n--- FOR LOOP ---")
            print("Repeats a block of code for each item in a sequence.")
            print("\nExample:")
            print("for i in range(1, 10):")
            print("    print(i)")
            print("\nOutput: \n1 \n2 \n3 \n4 \n5 \n6 \n7 \n8 \n9")

        elif choice == "2":
            print("\n--- WHILE LOOP ---")
            print("Repeats code as long as the condition is True.")
            print("\nExample:")
            print("x = 1")
            print("while x <= 3:")
            print('    print("Repeat")')
            print("    x += 1")
            print("\nOutput: \nRepeat \nRepeat \nRepeat")

        elif choice == "3":
            print("\n--- BREAK STATEMENT ---")
            print("Immediately stops the loop.")
            print("\nExample:")
            print("for i in range(1, 6):")
            print("    if i == 4:")
            print("        break")
            print("    print(i)")
            print("\nOutput: \n1 \n2 \n3")

        elif choice == "4":
            print("\n--- CONTINUE STATEMENT ---")
            print("Skips the current iteration and moves to the next one.")
            print("\nExample:")
            print("for i in range(1, 8):")
            print("    if i == 2:")
            print("        continue")
            print("    print(i)")
            print("\nOutput: \n1 \n3 \n4 \n5 \n6 \n7")

        elif choice == "5":
            break
        else:
            print("Invalid choice! Please make sre your number is ranging 1-5 only")
        pause()

#6. LISTS 
def lists_program():

    while True:
        clear_screen()
        print("\n======= LISTS =======")
        print("1. Create List")
        print("2. List Methods and Functions")
        print("3. Accessing a List")
        print("4. Dictionary ")
        print("5. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            print("\n--- CREATE LIST ---")
            print("A list stores multiple items in one variable.")
            print("\nExample:")
            print("naruto_s = ['Naruto', 'Sasuke', 'Sakura']")
            print("print(naruto_s)")
            print(" ")
            print("Output: \n['Naruto', 'Sasuke', 'Sakura']")


        elif choice == "2":
            print("\n--- LIST METHODS AND FUNCTIONS ---")
            print("append() - Adds an item at the end.")
            print("insert() - Adds an item at a specific position.")
            print("pop()    - Removes an item using its index.")
            print("remove() - Removes an item by its value.")
            print("len()    - Returns the number of items.")
            print("\nExample:")
            print("fruits = ['Apple', 'Mango', 'Lansones']")
            print('print(fruits)')
            print("fruits.append('Orange')")
            print('print(fruits)')
            print("fruits.insert(0, 'Banana')")
            print('print(fruits)')
            print("fruits.remove('Mango')")
            print('print(fruits)')
            print("fruits.pop(0)")
            print('print(fruits)')
            print("print(len(fruits))")
            print(" ")
            print("Output: \n['Apple', 'Mango', 'Lansones'] \n['Apple', 'Mango', 'Lansones', 'Orange'] \n['Banana', 'Apple', 'Mango', 'Lansones', 'Orange'] \n['Banana', 'Apple', 'Lansones', 'Orange'] \n['Apple', 'Lansones', 'Orange'] \n3")

        elif choice == "3":
            print("\n--- ACCESSING A LIST ---")
            print("Use an index to access an individual item.")
            print("List indexing starts at 0.")
            print("Negative indexing:")
            print("lists[-1] accesses the last item.")
            print("\nExample:")
            print("heroes = ['Aamon', 'Alucard', 'Claude', 'Rafaela', 'Guinever', 'Dyrroth', 'Floryn', 'Granger', 'Julian',  'Lesley', 'Xavier', 'Zilong']")
            print("print(heroes[0])")
            print("print(heroes[2])")
            print("print(heroes[5])")
            print("print(heroes[-6])")
            print("print(heroes[-2])")
            print("\nOutput: \nAamon \nClaude \nDyrroth \nFloryn \nXavier")

        elif choice == "4": #Actvity 22
            #2d dimnesional list 
            print("\n--- DICTIONARY ---")
            #Heroes I use in MLBB
            #level 4 === Heroes Lore and Title ===
            Aamon = ["After the late Duke Paxley was presumed dead, Aamon was not only left with the responsibilities of the entire family, but also his young brothers and sisters.", "Head of House Paxley; Duke of Shards"]
            Gus = ["Born into the prestigious House Paxley, Gusion was expected to follow his family's traditions of magic. However, he rejected their rigid expectations and chose to combine light magic with swordsmanship. His rebellious nature often put him at odds with his family, particularly his older brother Aamon.", "Holy Blade"]
            Alu = ["After losing his father during a disastrous battle against demons, Alucard devoted himself to demon hunting. He trained at the Monastery of Light and became an Arbiter of Light. However, after discovering the truth surrounding his father's disappearance and the Church's treatment of him, he abandoned the institution and continued hunting demons independently.", "Demon Hunter"]

            Dyr = ["Born as the young prince of the Moniyan Empire, Dyrroth was kidnapped by the forces of the Abyss as an infant. Raised by Alice and the Abyss, he eventually became the Prince of the Abyss and one of its most formidable warriors, standing against the empire he was originally born to inherit.", "Prince of the Abyss"]
            Yz = ["Once the Black Dragon's reincarnation, Yu Zhong sought to reclaim the power of the Black Dragon and restore his position in Cadia Riverlands. Through his ambition, manipulation, and pursuit of the Dragon Altar's power, he became a formidable force determined to reshape the region.","Black Dragon"]
            Zil = ["Born in the Cadia Riverlands, Zilong was chosen by the Great Dragon and raised in the Dragon Altar. He received the mission of traveling across the Land of Dawn to restore balance and protect those in need, becoming one of the Great Dragon's most trusted warriors.", "Spear of Dragon"]

            Tig = ["A distinguished knight of the Moniyan Empire, Tigreal rose through the ranks of the Light's Order through courage and dedication. Despite suffering a devastating defeat during an expedition to the Northern Vale, he returned to the empire and continued serving as one of its greatest military commanders.", "Warrior of Dawn"]
            Flor = ["Floryn was brought into existence through Belerick's efforts to create the Oasis in the Agelta Drylands. After discovering the suffering caused by the desert's harsh environment, she left her home with Dew, a magical creature born from the seed containing Belerick's power. Together, they travel to restore greenery and bring hope to the desert.", "Budding Hope"]
            Rafa = ["An angel of the Monastery of Light, Rafaela was born with the power to heal and bring peace. She dedicates herself to helping the wounded and protecting humanity from evil. She is also the twin sister of Argus, whose fall from grace placed them on opposing sides.", "Wings of Holiness"]


            Claude = ["Growing up in such a place as an orphan, Claude learned to survive through stealing and deception. He eventually became a notorious thief, accompanied by his partner Dexter. His reputation grew through daring heists and his rivalry with the authorities, particularly Bruno.", "Partners in crime"]
            Lesley = ["Lesley was raised in the Vance family after her father, who served the family, was killed. She eventually became the family's guardian and assassin, protecting Harley, the young heir of the Vance household. Despite her cold and professional nature, she cares deeply for her adopted family.", "Deadly Sniper"]
            Granger = ["Granger's childhood was destroyed when demons attacked his hometown and killed his parents. The trauma left him haunted by the sounds of their final moments. After finding temporary comfort through music at the Monastery of Light, he became a demon hunter. Following the death of the priest who helped him, Granger embraced his role as a hunter and turned every battle into a requiem for those he lost.", "Death Chanter"]

            Xav = ["Born into a family that served the Monastery of Light, Xavier was expected to become a devoted follower of the Church. However, he grew disillusioned with its rigid doctrines and eventually joined the Forsaken Light. He became a powerful wielder of light magic, fighting for his own understanding of justice and freedom.", "Defier of Light"]
            Valen = ["The one who outlived her death: A Former Duchess of House Paxley in the Moniyan Empire who turned to dark magic to revive her fallen husband, Irlan, after being betrayed during a battle against the Abyss.", "Prophetess of the Night"]
            Luo_Yi = ["A practitioner of Yin-Yang magic from Cadia Riverlands, Luo Yi was once involved in the conflict surrounding the Great Dragon and the Black Dragon. She became Yu Zhong's devoted follower after recognizing his identity as the Black Dragon's reincarnation, helping him pursue his ambitions.", "Yin-Yang Geomancer"]

            Julian = ["Julian was raised by the Church of Light after being abandoned as a child. He was trained as one of its Scarlet Shadows, carrying out missions alongside Xavier and Melissa. However, after discovering the truth about his past and the Church's secrets, he turned against the institution that had raised him.", "Scarlet Raven"]
            Guin = ["Born into the prestigious Baroque family, Guinevere displayed exceptional talent for magic from a young age. Her family intended to arrange her marriage to strengthen their political influence, but Guinevere refused to let others dictate her future. She pursued her own path and developed a close friendship with Lancelot and other companions.", "Ms. Violet"]
            Saber = ["Originally a human from the technologically advanced city of Eruditio, Saber was kidnapped and subjected to experiments that transformed him into a powerful cyborg swordsman. After escaping the organization responsible for his transformation, he wandered the Land of Dawn, seeking freedom and answers about his past.", "Wandering Sword"]

            #level 3 === Lanes or roles I use them ===
            Jungler = {"Aamon" : Aamon, "Alucard" : Alu, "Gusion" : Gus}
            Exp = {"Dyrroth" : Dyr, "Yu Zhong" : Yz, "Zilong" : Zil}
            Roam = {"Tigreal" : Tig, "Rafaela" : Rafa, "Floryn" : Flor}
            Mid = {"Xavier" : Xav, "Valentina" : Valen, "Luo Yi" : Luo_Yi}
            Gold = {"Lesley" : Lesley, "Claude" : Claude, "Granger" : Granger}
            Flex = {"Julian" : Julian, "Guinevere" : Guin, "Saber" : Saber}

            #level 2 === One lane only vs Rotating the whole map ===
            one_lane = {"Exp Lane" : Exp, "Mid Lane" : Mid, "Gold Lane" : Gold}
            Rot = {"Jungle" : Jungler, "Roamer" : Roam, "Role fill" : Flex}



            print("HEROES THAT I MAIN IN PARTICULAR ROLES ON MOBILE LEGENDS BANG BANG")


            #level 1 main dictionary
            MLbb = {"Heroes I use with fixed lane": one_lane, "Heroes I use rotating the whole map": Rot}

            print()
            print("=== 1. Going down one level at a time ===")
            print(MLbb["Heroes I use rotating the whole map"]["Jungle"]["Aamon"][1])

            print()
            print("=== 2. Loop level 1: Categories ===")
            for category in MLbb:
                print(category)

            print()
            print("=== 3. Loop levels 1-2: roles and lanes ===")
            for category, lanes in MLbb.items():
                print(category)
                for lane in lanes:
                    print("  -", lane)

            print()
            print("=== 4. Loop all levels ===")
            for category, lanes in MLbb.items():
                print(category)
                for lane, heroes in lanes.items():
                    print("  " + lane)
                    for name, info in heroes.items():
                        print()
                        print("    " + name)
                        print("      Lore:", info[0])
                        print("      Title:", info[1])
                        print()

            print()
            print("=== 5. Count every hero ===")
            count = 0
            for lanes in MLbb.values():
                for heroes in lanes.values():
                    for name in heroes:
                        count = count + 1
            print("Total heroes:", count)

            print()
            print("=== 6. Search for a hero ===")
            search = "Aamon"
            found = False
            for category, lanes in MLbb.items():
                for lane, heroes in lanes.items():
                    if search in heroes:
                        print(search, "is under", lane, "(" + category + ")")
                        print("Title:", heroes[search][1])
                        found = True
            if found == False:
                print(search, "not found.")


            print()

            
        elif choice == "5":
            break
        else:
            print("Invalid choice! Please make sre your number is ranging 1-5 only")
        pause()



#7. FUNCTIONS

def functions_program():
    while True:
        clear_screen()
        print("\n========== FUNCTIONS ==========")
        print("1. Defining a Function")
        print("2. Calling a Function")
        print("3. Limits of a Function")
        print("4. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            print("\n--- DEFINING A FUNCTION ---")
            print("A function is a reusable block of code that performs a specific task.")
            print("It is created using the def keyword, followed by a function name and parentheses.")
            print("\nExample:")
            print("def greet():")
            print("    print('Hola!')")
            print(" ")
            print("Output:")
            print("No output yet. Defining a function alone does not execute its code.")


        elif choice == "2":
            print("\n--- CALLING A FUNCTION ---")
            print("A function is executed by calling its name followed by parentheses ().")
            print("A function can be called multiple times after it has been defined.")
            print(" ")
            print("Example:")
            print("def greet():")
            print('    print("Welcome to the shop!")')
            print(" ")
            print("greet()")
            print("greet()")
            print(" ")
            print("Output:")
            print("Welcome to the shop!")
            print("Welcome to the shop!")
        

        elif choice == "3":
            print("Functions have certain requirements to execute properly.")
            print(" ")
            print("1. MISSING PARENTHESES")
            print("Calling a function without parentheses will not execute it.")
            print("Example: greet")
            print("Correct: greet()")

            print(" ")
            print("2. USING PRINT INSTEAD OF RETURN")
            print("Using print instead of return does not send a usable result back.")
            print("The function returns None if no return statement is provided.")

            print(" ")
            print("3. MISSING ARGUMENT")
            print("A function requires all necessary arguments unless default values are provided.")
            print("Example:")
            print('def bill(name, kilos):')
            print("    return kilos * 60")
            print('bill("Ana")')
            print("Output: TypeError - missing required argument")

            print(" ")
            print("4. CALLING BEFORE DEFINING")
            print("A function must be defined before it is called during normal program execution.")
            print("Otherwise, a NameError may occur.")

            print(" ")
            print("5. INCORRECT INDENTATION")
            print("The statements inside a function must be properly indented.")
            print("Incorrect indentation may cause an IndentationError.")

            print(" ")
            print("6. MISSING BASE CASE")
            print("A recursive function needs a stopping condition.")
            print("Without one, it may cause a RecursionError.")

        elif choice == "4":
            break
        else:
            print("Invalid choice! Please make sre your number is ranging 1-4 only")
        pause()
main()
