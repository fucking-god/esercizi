import json
from pathlib import WindowsPath
path = WindowsPath('c:/', 'Users', 'Luca', 'Desktop', 'looca', 'json', 'quizzes.json') 

risposte_corrette: int = 0

with open(path, 'r') as f:
    questions = json.load(f)

for question in questions:
    print(question['question'])
    print('\n'.join(ans for ans in question['answers']))
    response = int(input('Scrivi l\'indice della risposta corretta (a partire da 0): '))
    if response == question['correct_index']:
        risposte_corrette += 1

print(f'Hai indovinato {risposte_corrette} domande!')