dividendo = float(input('Inserisci qui il dividendo: '))
divisore = float(input('Inserisci qui il divisore: '))

if divisore != 0:
    quoziente = dividendo / divisore
    print(f'Il quoziente e` {quoziente}')
else:
    print('Il divisore non puo` essere 0!')