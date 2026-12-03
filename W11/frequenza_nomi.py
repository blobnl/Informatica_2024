'''
stampare in ordine di frequenza decresecente
i primi 10 first name più frequenti
nell'elenco degli iscritto al corso di informatica
ALGORITMO

per ogni studente
    se nome presente in elenco -> aggiorna nome
    altrimenti inserisci nome (occ = 1)
    
ordina isnsieme coppie nome, occorrenza in ordine decrsc. di occ.
stampa i primi N


'''
import csv
import operator


def main():
    FILENAME = '14BHDWZ_2027.csv'
    N_NOMI = 5
    
    elenco = {}
    with open(FILENAME, 'r') as file:
        reader = csv.DictReader(file)
        for studente in reader:
            nome = studente["NOME"]
            
            if nome not in elenco:
                elenco[nome] = 1
            else:
                elenco[nome] += 1
                
            # elenco[nome] = elenco.get(nome, 0) + 1
            
    elencoOrdinato = sorted(elenco.items(), key = operator.itemgetter(1,0),
                           reverse = True)
    
    for i in range(N_NOMI):
        studente = elencoOrdinato[i]
        print(f'{studente[0]:20} {studente[1]}')
            

main()