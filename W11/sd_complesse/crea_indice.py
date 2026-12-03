'''
Vogliamo costruire un indice analitico conoscendo i numeri di pagina in 
cui i termini sono presenti. 
Supponiamo di partire da un file di testo nel seguente formato:

<pagina>:<parola>

Il file riporta ogni occorrenza di ciascun termine da includere 
nell'indice analitico e la pagina in cui tale termine compare

Se un termine compare più di una volta nella stessa pagina, 
l'indice analitico dovrà inserire tale pagina una sola volta

L'output del programma dovrà essere una lista di termini, 
in ordine alfabetico, seguito dai numeri di pagina in cui 
tale termine compare, separati da virgole:

example: 7, 10
index: 7
program: 7, 11
set: 20
type: 6, 8

'''
import csv

def creaIndice(filename):
    indice = {}
    with open(filename) as file:
        reader = csv.reader(file, delimiter = ':')
        for record in reader:
            (pagina, parola) = (int(record[0]), record[1])
            # aggiorna struttura dati
            if parola not in indice:
                indice[parola] = {pagina}
            else:
                indice[parola].add(pagina)
            # indice.get(parola, set()).add(pagina)
            
    return indice
        
def stampaIndice(indice):
    for parola in sorted(indice):
        pagine = sorted(indice[parola])
        for i in range(len(pagine)):
            if i == 0:
                print(f'{parola}: {pagine[i]}', end = '')
            else:
                print(f', {pagine[i]}', end = '')
                
        print()
            

def main():
    indice = creaIndice('indexdata.txt')
    stampaIndice(indice)
    
    
    
main()