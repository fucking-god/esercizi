import requests
from dotenv import load_dotenv

import os

load_dotenv('.env')

API_KEY = os.getenv("CUR_API_KEY")

first_cur = input('Inserisci la prima valuta: ')
sec_cur = input('Inserisci la seconda valuta: ')
amount = float(input('Inserisci il valore da convertire: '))

r = requests.get(f'https://v6.exchangerate-api.com/v6/{API_KEY}/pair/{first_cur}/{sec_cur}/{amount}')

rjson = r.json()
print(f'{amount} {first_cur} sono {rjson["conversion_result"]:.2f} in {sec_cur}')