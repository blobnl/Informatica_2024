'''
'''

import csv
import operator


def leggiNavi(filename):
    classi = {}
    navi = {}
    with open(filename, 'r') as file:
        reader = csv.reader(file, delimiter=';')
        for row in reader:
            (ID, nome, classe, cap) = (row[0], row[1], row[2], int(row[3]))
            
            if classe not in classi:
                classi[classe] = []
            classi[classe].append(ID)
            
            navi[ID] = {'nome': nome, 'cap': cap, 'salti': 0, 'tot': 0, 'eff': 0}
            
    #print(classi, navi)
    return (classi, navi)

def aggiornaNavi(filename, navi):
    with open(filename, 'r') as file:
        reader = csv.reader(file, delimiter=' ')
        for row in reader:
            (ID, qta) = (row[1], int(row[2]))
            navi[ID]['salti'] += 1
            navi[ID]['tot'] += qta
            
    #print(navi)
    return

def main():
    (classi, navi) = leggiNavi('navi.csv')
    aggiornaNavi('salti.log', navi)
    
    # riepilogo per classe
    for classe in sorted(classi):
        lista = classi[classe] 
        somma = 0
        salti = 0
        for ID in lista:
            (totNave, saltiNave) = (navi[ID]['tot'], navi[ID]['salti'])
            somma += totNave
            salti += saltiNave
            
        print(f'Classe: {classe}')
        print(f'\totale Xenonite: {somma}')
        print(f'\tMedia per salto: {somma/salti:.2f}')
        
    # riepilogo per nave
    for ID in navi:
        navi[ID]['eff'] = navi[ID]['tot'] / (navi[ID]['cap'] * navi[ID]['salti'])
        
    naviOrdinate = sorted(navi.values(), 
                key = operator.itemgetter('eff'), reverse = True)
    
    print('Classifica Efficienza:')
    for (idx, nave) in enumerate(naviOrdinate):
        print(f'{idx+1:3d}. {nave["nome"]} - Efficienza: {nave["eff"]:.2f}')

main()