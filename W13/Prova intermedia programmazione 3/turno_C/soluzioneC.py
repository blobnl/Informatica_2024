'''

'''

import csv
import operator

def leggiAttivita(filename):
    insiemeAttivita = {}
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            (attivita, durata) = (row[1], int(row[2]))
            if attivita not in insiemeAttivita:
                insiemeAttivita[attivita] = {'ctr' : 0, 'somma': 0}
            insiemeAttivita[attivita]['ctr'] += 1
            insiemeAttivita[attivita]['somma'] += durata

    # print(insiemeAttivita)
    return insiemeAttivita

    


def main():
    insiemeAttivita = leggiAttivita('attivita.csv')
    medie = []
    for (attivita, dati) in insiemeAttivita.items():
        media = dati['somma'] / dati['ctr']
        medie.append((attivita, media))

    medie.sort(key = operator.itemgetter(1), reverse = True)

    print(f'Durata media per attività:')
    for (attivita, media) in medie:
        print(f'{attivita}: {media:.1f}')


main()