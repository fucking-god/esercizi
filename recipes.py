import requests
from dotenv import load_dotenv

import os

load_dotenv('.env')

API_KEY = os.getenv('REC_API_KEY')

nome_ricetta = input('Inserisci il nome della ricetta: ')

r = requests.get(f'https://api.api-ninjas.com/v2/recipe?title={nome_ricetta}', headers={'X-Api-Key': API_KEY})

rjson = r.json()

for result in rjson:
    print(f'Ricetta: {result["title"]}')
    print(f'Ingredienti: {result["ingredients"]}')
    print(f'Quantita: {result["servings"]}')
    print(f'Istruzioni: {result["instructions"]}\n\n')