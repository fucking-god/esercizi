import json
from pprint import pprint
from pathlib import WindowsPath
path = WindowsPath('c:/', 'Users', 'Luca', 'Desktop', 'looca', 'json', 'spesa.json') 

def read_list() -> list:
    with open(path, 'r') as f:
        spesa = json.load(f)
        return spesa

def add_element() -> None:
    spesa = read_list()
    name = input('Inserisci il nome del prodotto: ')
    amount = int(input('Inserisci la quantita del prodotto: '))
    price = float(input('Inserisci il prezzo del prodotto: '))
    with open(path, 'w') as f:
        spesa.append({
            'Nome': name,
            'Quantita': amount,
            'Prezzo': price
        })
        json.dump(spesa, f, indent=4)

def remove_element() -> None:
    spesa = read_list()
    index = int(input('Scrivi l\'indice dell\'elemento che vuoi rimuovere (a partire da 0): '))
    spesa.pop(index)
    with open(path, 'w') as f:
        json.dump(spesa, f, indent=4)

def edit_element() -> None:
    spesa = read_list()
    index = int(input('Scrivi l\'indice dell\'elemento che vuoi modificare (a partire da 0): '))
    name = input('Inserisci il nuovo nome del prodotto: ')
    amount = int(input('Inserisci la nuova quantita del prodotto: '))
    price = float(input('Inserisci il nuovo prezzo del prodotto: '))
    spesa.pop(index)
    spesa.append({
            'Nome': name,
            'Quantita': amount,
            'Prezzo': price
        })
    with open(path, 'w') as f:
        json.dump(spesa, f, indent=4)

pprint(read_list())

while True:
    print('\nScrivi il numero corrispondente all\'azione:')
    print('1. Aggiungi un elemento')
    print('2. Rimuovi un elemento')
    print('3. Modifica un elemento')
    print('4. Leggi la lista')
    print('5. Esci')
    risposta = input('Opzione: ')
    match risposta:
        case '1':
            add_element()
        case '2':
            remove_element()
        case '3':
            edit_element()
        case '4':
            pprint(read_list())
        case '5':
            break