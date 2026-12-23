'''
ALGORITMO:
- media per casata 
- studente con media + alta
- materia + facile e difficile

sol 1 (??)
1 diz x casata, stud, mat
-> ricerca e aggiornamento 1 operazione
-> ordinamento su coppie (chiave, valore = media)
media = somma voti / numero voti
diz -> [somma, num voti]
diz -> media = somma/num_voti


per ogni risultato:
    - aggiorna casate
    - aggiorna studenti
    - aggiorna materie

calocla medie per ogni dizionario

stampa casate -> ordina items() per valore
stampa max studente -> cerca max rispetto a media
stampa min e max materia -> ordina per media, prendo primo e ultimo

'''
import csv
from operator import itemgetter

def aggiornaDict(dizionario, chiave, valore):
    # se chiave non è presente, aggiungi elemento in dict, altrimenti aggiorna
    if chiave not in dizionario:
        dizionario[chiave] = {'somma' : valore, 'voti' : 1}
    else:
        dizionario[chiave]['somma'] += valore
        dizionario[chiave]['voti'] += 1


def leggiRisultati(filename):
    casate = {}
    studenti = {}
    materie = {}
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            voto = int(row['punti'])
            aggiornaDict(casate, row['casata'], voto)
            aggiornaDict(studenti, (row['nome'], row['cognome']), voto)
            aggiornaDict(materie, row['materia'], voto)

    return (casate, studenti, materie)

def calcolaMedie(dizionario):
    # per ognielemento di dizonario, calcola media e assegnala alla chiave
    for (chiave, dati) in dizionario.items():
        dizionario[chiave] = dati['somma'] / dati['voti']

def main():
    (casate, studenti, materie) = leggiRisultati('risultati.csv')
    calcolaMedie(casate)
    calcolaMedie(studenti)
    calcolaMedie(materie)

    print('Media dei punti per casata:')
    for (casata, media) in sorted(casate.items(), key = itemgetter(1), reverse = True):
        print(f'- {casata}: {media:.2f}')

    print()
    maxStudente = max(studenti.items(), key = itemgetter(1))
    (nome, cognome) = maxStudente[0]
    voto = maxStudente[1]
    print(f'Studente con la media più alta: {nome} {cognome} ({voto:.2f})')

    # ordina materie
    print()
    materieOrdinate = sorted(materie.items(), key = itemgetter(1))
    facile = materieOrdinate[-1]
    difficile = materieOrdinate[0]
    print(f'Materia più facile: {facile[0]} ({facile[1]:.2f})\n')
    print(f'Materia più difficile: {difficile[0]} ({difficile[1]:.2f})')

main()