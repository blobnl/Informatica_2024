'''
stampare ifnormazioni x provincia, dividendo bravi/cattivi
-> delta(%prov, %reg) %prov - % reg >= 0 --> dolciume, else --> carbone

(prov, reg, %prov, %reg) -> prov.csv -> regioni,csv

leggi i dati delle regioni
    -> dizionario(regione, %reg)
per ogni provincia
    %reg = percentuale regione
    delta = %prov - % regione
    se delta >= 0
        memorizza (prov, reg, %prov, %reg) in elenco bravi
    altrimenti, memorizza in elenco cattivi

stampa bravi in ordine
stampa ctativiin ordine

'''

import csv
from operator import itemgetter

def leggiRegioni(filename):
    regioni = {}
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            (regione, perc) = (row[0], float(row[1]))
            regioni[regione] = perc

    return regioni

def leggiProvince(filename, regioni):
    dolciumi = []
    carbone = []
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            (regione, provincia, pProv) = (row[0], row[1], float(row[2]))
            pReg = regioni[regione]
            dato = (provincia, regione, pProv, pReg)

            if pProv > pReg:
                dolciumi.append(dato)
            else:
                carbone.append(dato)

    return (dolciumi, carbone) 

def stampaProvince(elenco, etichetta):
    for p in sorted(elenco, key = itemgetter(0)):
        print(f'{p[0]:30s} {p[1]:30} {p[2]:.1f} {p[3]:.1f} {etichetta}')

def main():
    regioni = leggiRegioni('regioni.csv')
    #print(regioni)
    (dolciumi, carbone) = leggiProvince('province.csv', regioni)
    # stampa elenchi ordinati
    stampaProvince(dolciumi, 'dolciume')
    stampaProvince(carbone, 'carbone')


main()