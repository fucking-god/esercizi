import random
import string

characters = ''

lenght = int(input('Inserisci la lunghezza della password: '))
upper_case = input('La password deve essere in maiuscolo? Y/n: ')
special = input('La password deve contenere caratteri speciali? Y/n: ')

if upper_case == 'Y' or 'y':
    characters += string.ascii_uppercase
    characters += string.ascii_lowercase
elif upper_case == 'N' or 'n':
    characters += string.ascii_lowercase

if special == 'Y' or 'y':
    characters += string.punctuation

password = ''.join(random.choice(list(characters)) for i in range(lenght))

print(f'La tua password e` {password}')