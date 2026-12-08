'''
per ogni riga del file in ingresso:
    - aggiorna elenco paesi
    - aggiorna elenco forme
    - aggiorna max_avvistamento

stampa output
'''
import csv
import operator

def leggiFileAvvistamenti(filename):
    paesi = {}
    forme = {}
    max_avvistamento = ('', -1, '') # (descrizione, durata, forma)

    with open(filename, 'r', encoding = 'utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            (paese, forma, durata, desc) = (row[2], row[3], int(row[4]), row[5])
            # aggiorna elenco paesi
            paesi[paese] = paesi.get(paese, 0) + 1
            # aggiorna elenco forme
            forme[forma] = forme.get(forma, 0) + 1
            # aggiorna max_avvistamento
            if durata > max_avvistamento[1]:
                max_avvistamento = (desc, durata, forma)

    # recupero max occorrenze
    # 1. ordinare gli items del dizionario per occorrenza (paese, occorrenza)
    # 2. calcolare il massimo delle coppie (paese,occorrenze) rispetto al campo occorrenze
    max_paese = max(paesi.items(), key = operator.itemgetter(1))
    max_forma = max(forme.items(), key = operator.itemgetter(1))

    return (max_paese, max_forma, max_avvistamento)
    


def main():
    (nazione, forma, avvistamento) = leggiFileAvvistamenti('ufo_sightings.csv')
    # stampa output
    print(f'Paese con il maggior numero di avvistamenti: {nazione[0]}')
    print(f'Forma di UFO più comunemente segnalata: {forma[0]}')
    print(f'Avvistamento di durata più lunga: {avvistamento[0]} (Durata: {avvistamento[1]} secondi, Forma: {avvistamento[2]})')

main()

