import random
import requests

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

def add_adjective(name: str) -> str:
    with open("adjectives.txt", "r") as f:
        adjectives = f.read().splitlines()
        filtered = filter(lambda x: x.startswith(name[0]), adjectives)
        if not filtered: return name
        else: return random.choice(list(filtered)) + " " + name

def random_pokemon() -> tuple[str, str, str]:
    max = 10000
    
    # call index endpoint to get a random pokemon
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon?limit={max}")
    pokemon = random.choice(response.json()["results"])
    name = pokemon["name"]
    
    # call pokemon specific endpoint
    details = requests.get(pokemon["url"]).json()
    
    # get links to assets
    image: str = details["sprites"]["other"]["official-artwork"]["front_default"]
    cry: str = details["cries"]["latest"]

    # return relevant details
    return (add_adjective(name), image, cry)

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def show_page(request: Request):
    name, image, cry = random_pokemon()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"name": name, "image": image, "cry": cry}
    )