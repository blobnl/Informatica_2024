'''

'''

import csv


def leggiPersonaggi(filename):
    personaggi = []
    with open(filename, 'r', encoding ='utf-8') as file:
        reader = csv.DictReader(file, delimiter = ';')
        # personaggi = list(reader) # list() converte in lista il contenitore di dict
        for p in reader:
            personaggi.append(p)

    return personaggi

def stampaPersonaggio(p):
    # Alex - Sesso: Uomo, Colore capelli: Nero, Lunghezza capelli: Corti, Baffi
    # Nome;Sesso;Colore Capelli;Lunghezza Capelli;Occhiali;Cappello;Baffi;Barba;Pelato
    print(f"{p['Nome']} - Sesso: {p['Sesso']}, Colore capelli: {p['Colore Capelli']}, Lunghezza capelli: {p['Lunghezza Capelli']}", end = '')
    chiavi = ['Occhiali','Cappello','Baffi','Barba','Pelato']
    for chiave in chiavi:
        if p[chiave] == 'SI':
            print(', ', chiave, end = '')
    print()

def stampaPersonaggi(header, elenco):
    print(header)
    for p in elenco:
        stampaPersonaggio(p)

def main():
    personaggi = leggiPersonaggi('personaggi.txt')
    stampaPersonaggi('Personaggi del gioco:', personaggi)

    # lettura domande
    with open('domande1.txt', 'r') as file:
        domanda = 1
        for riga in file:
            parti = riga.strip().split('=')
            (chiave, valore) = (parti[0], parti[1])

            filtrati = []
            for personaggio in personaggi:
                if personaggio[chiave] == valore:
                    filtrati.append(personaggio)

            stampaPersonaggi(f'\nMossa {domanda} - domanda: {chiave} =  {valore}\nPersonaggi selezionati:', filtrati)
            personaggi = filtrati
            domanda += 1

    print()
    # termine domande
    if len(personaggi) == 1:
        print("Gioco terminato, hai vinto! E' stato selezionato:")
        stampaPersonaggio(personaggi[0])
    else:
        print('Peccato, hai perso :-(')


main()