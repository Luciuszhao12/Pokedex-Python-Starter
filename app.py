## Open the JSON file of pokemon data
## create variable "data" that represents the enitre pokedex list
# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.
# Add a language choice feature and print the pokemons name based on the user input
# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user
#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 
#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!

import json
pokedex = open("./pokedex.json", encoding="utf8")
data = json.load(pokedex)


language = input("What language would you like, English, French, Chinese or Japanese: ").lower()
def find_pokemon():  
    for pokemon in data:
        print(pokemon["name"][language])
#find_pokemon()



def type():
        x = input("What type of pokemon would you like: ").title()
        found = False
        for pokemon in data:
            if x in pokemon["type"]:
                print(pokemon["name"][language])
                found = True
        if found == False:
            print("this type doesn't exist")
#type()

def specific_pokemon():
        y = input("What pokemon would you like: ").capitalize()
        specific = False
        for pokemon in data:
            if y in pokemon["name"][language]:
                print(pokemon["name"][language])
                specific = True
        if specific == False:
            print("this pokemon doesn't exist")
#specific_pokemon()

import json
moves = open("./moves.json", encoding="utf8")
mata = json.load(moves)

z = input("What pokemon's type's moves: ").capitalize()
def move():
    ability = False
    for pokemon in mata:
        if z in pokemon["type"]:
            print(pokemon["ename"])
            ability = True
    if ability == False:
        print("This type doesn't exist")
move()