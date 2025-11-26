massa = float(input('Inserisci la tua massa in kg: '))
altezza = float(input('Inserisci la tua altezza in m: '))

bmi = massa / ( altezza ** 2)
print(f"Il tuo indice di massa corporea e` di {bmi}")

if bmi < 18.5:
    print('Sei sottopeso!')
elif bmi >= 18.5 and bmi < 25:
    print('Sei normopeso!')
elif bmi >= 25 and bmi < 30:
    print('Sei sovrappeso!')
elif bmi >= 30:
    print("Sei obeso!")