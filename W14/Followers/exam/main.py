'''
stampa totali
stampa elenco in ordine alfabetico -> id nome, follower followed -> follow.csv

stampa numero e elenco coppie id reciproci
A->B && B->A

id -> followed --> elenco (set)
(a,B) (b,a) ??? id numerici a < b

utenti = {}
per ogni riga di utenti
    crea record (id -> nome, n° follower = 0, set() followed )

per ogni (a,b) di follow
    aggiorna follower di a
    aggiorna set followed di b

reicreca repricoci
    per ogni a in utenti:
        per ogni b in elenco followed di a:
            se a si trova in elenco followed di b && a > b:
                aggiungi (a,b) in elenco reciproci

stampa

    
'''
import csv

def leggiUtenti(filename):
    utenti = {}
    with open(filename, 'r') as file:
        reader = csv.DictReader(file, delimiter=';')
        for row in reader:
            (id, nome) = (int(row['id_utente']), row['nome'])
            utenti[id] = {'nome': nome, 'follower': 0, 'followed': set()}

    return utenti

def aggiornaUtenti(utenti, filename):
    relazioni =0
    with open(filename, 'r') as file:
        reader = csv.DictReader(file, delimiter=';')
        # id_follower;id_followed
        for row in reader:
            relazioni += 1
            (a,b) = (int(row['id_follower']), int(row['id_followed']))
            utenti[a]['followed'].add(b)
            utenti[b]['follower'] += 1

    return relazioni


def main():
    utenti = leggiUtenti('utenti.csv')
    relazioni = aggiornaUtenti(utenti, 'follow.csv')
    print(f'Numero totale di utenti: {len(utenti)}')
    print(f'Numero totale di relazioni di follow: {relazioni}')

    print(f'{"id":3s} {"nome":10s} {"follower":10s} {"followed":10s}')
    for (id, dati) in utenti.items():
        (nome, follower, followed) = (dati['nome'], dati['follower'], len(dati['followed']))
        print(f'{id:3d} {nome:10s} {follower:10d} {followed:10d}')

    # relazioni reciproche
    relazioni = []
    for a in utenti:
        for b in utenti[a]['followed']:
            if a in utenti[b]['followed'] and a < b:
                relazioni.append((a,b))

    print(f'Numero totale di coppie reciproche: {len(relazioni)}')
    print('Coppie: ', end = '')
    for (a,b) in relazioni:
        print(f'({a},{b}) ', end = '')

    print()


main()
