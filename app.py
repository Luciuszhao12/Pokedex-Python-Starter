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
language = input("What language would you like: ")
def find_pokemon():
    for pokemon in data:
        print(pokemon["name"][language])
find_pokemon()

x = input("What type of pokemon would you like: ").capitalize()
def type():
    for pokemon in data:
        if x in pokemon["type"]:
            print(pokemon["name"][language])
    else:
        print("There wasn't this type")
type()

y = input("What pokemon would you like: ").capitalize()
def specific_pokemon():
    for pokemon in data:
        if y in pokemon["name"][language]:
            print(pokemon["name"][language])
    else:
        print("This pokemon doesn't exist")
specific_pokemon()

import json
moves = open("./moves.json", encoding="utf8")
mata = json.load(moves)

z = input("What pokemon's moves do you want: ").capitalize()
def move():
    for pokemon in mata:
        if z in pokemon["name"][language]:
            print(pokemon["ename"][language])
    else:
        print("This pokemon doesn't exist")
move()