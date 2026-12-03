'''
calcolo incassi vendite per categoria
'''
import csv
import operator

incassi = {}

with open('vendite.csv', 'r') as file:
    reader = csv.DictReader(file, fieldnames= ['categoria', 'incasso'])
    for incasso in reader:
        (categoria, valuta) = (incasso['categoria'], float(incasso['incasso'])) 
        incassi[categoria] = incassi.get(categoria, 0) + valuta
        
for (categoria, incasso) in sorted(incassi.items(), 
            key = operator.itemgetter(1), reverse = True):
    print(f'{categoria:20s}{incasso:10.2f}')   
