'''
materiali ={}
per ogni linea del file in ingresso:
    estrai (materiale, qta)
    se materiale in materiali:
        aggirona quantità
    altrimenti
        inserisci coppia (materiale, qta)

ordina gli elementi (chiabe, valore) in ordine decrescente di valore
stampa elenco

'''

import operator
import csv

def leggiFileRaccolte(filename):
    materiali = {}
    with open(filename, 'r', encoding = 'utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            (materiale, qta) = (row[1], int(row[2]))
            #print(materiale, qta)
            if materiale in materiali:
                materiali[materiale] += qta
            else:
                materiali[materiale] = qta
            # alternativa
            # materiali[materiale] = materiali.get(materiale, 0) + qta

    #print(materiali)
    return materiali


def main():
    materiali = leggiFileRaccolte('raccolte.csv')
    elencoOrdinato = sorted(materiali.items(), key = operator.itemgetter(1,0), reverse = True)

    print('Materiali per peso totale:')
    for (materiale, qta) in elencoOrdinato:
        print(f'{materiale}: {qta}')


main()