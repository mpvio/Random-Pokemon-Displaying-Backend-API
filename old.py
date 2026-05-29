'''
# Interview Question: Alliterative Pokémon


Build a backend server app that can serve a single HTML page that does the following:

 

Try to focus on the simplest working product rather than production grade.

 

1. On load (or on button click), fetch a random Pokémon from the https://pokeapi.co/

2. Display the Pokémon's name paired with a random adjective that starts with the same letter — e.g. **"Brilliant Bulbasaur"** or **"Charming Charmander"**

3. Show the Pokémon's front sprite image alongside the name

 

A list of adjectives can be found here https://gist.github.com/hugsy/8910dc78d208e40de42deb29e62df913

 

**Bonus:** Add a way to request a Pokémon starting with a specific letter.

 

**Bonus:** Play the Pokémon's sound when the Pokémon is displayed.

'''

import random
import requests

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()

adjectives = []

def load_adjectives():
    global adjectives
    file = open("adjectives.txt", "r")
    adjectives = [line.strip() for line in file]
    file.close()

def get_adjective(name: str) -> str:
    global adjectives
    same_letter = []
    # for adj in adjectives:
    #     if adj[0] == name[0]: same_letter.append(adj)
    same_letter = [adj for adj in adjectives if adj[0] == name[0]]
    if not same_letter: return ""
    return random.choice(same_letter)

@app.get("/random", response_class=HTMLResponse)
def get_pokemon():
    num = random.randint(1, 1025)
    response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{num}')
    pokemon = response.json()
    
    # name + adjective
    name = pokemon["name"]
    adjective = get_adjective(name)
    if adjective:
        full_name = adjective + " " + name
    else:
        full_name = name
    # print(full_name)
    
    # front sprite
    # just printing address for now
    sprite = pokemon["sprites"]["front_default"]
    # print(sprite)
    
    # sound
    # just printing address
    cry = pokemon["cries"]["latest"]
    # print(cry)

    # return as dict
    html_string = f"<html><head><title>{full_name}</title></head><body><img src=\"{sprite}\"><audio controls><source src=\"{cry}\" type=\"audio/ogg\"></audio></body></html>"

    return html_string

@app.get("/", response_class=HTMLResponse)
def load_page():
    html_string = f"<html><head><title>GET POKEMON</title></head><body><a href=\"/pokemon\"><button>CLICK HERE</button></a></body></html>"
    return html_string

load_adjectives()

print(get_pokemon())
print(get_pokemon())
print(get_pokemon())