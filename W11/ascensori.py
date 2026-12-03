"""
L’azienda XYZ vuole lanciare una campagna di risparmio energetico,
chiedendo a tutti i lavoratori della sua sede di Torino di usare
l’ascensore soltanto per salire tra i piani e usare le scale per
scendere tra i piani.

Prima di promuovere l’iniziativa, l’azienda XYZ vi chiede di sviluppare
un programma per stimare il reale risparmio energetico ottenibile con
questa iniziativa.

Scrivete un programma che legga da file una serie di due interi
(piano di partenza e piano di arrivo dello spostamento di un dipendente)
e in uscita stampi la differenza di consumo energetico usando l’ascensore
sempre o solo per gli spostamenti in salita.

L’azienda ha un solo ascensore, che inizialmente si trova al piano 0,
e lo spostamento di un piano richiede un consumo di 100W


ALGORITMO
per ogni spostamento:
    aggiorna SR
    se lo spostamento è in salita:
        aggiorna CR
    
    
aggiorna acsensore(start,end):
    numeroPiani = abs(pianoAscensore - start) + abs(start - end)
    ascensore.piano = end
    ascensore.spostamenti +=numPiani
"""
WATT = 100

def aggiorna(ascensore, start, end):
    ascensore['sp'] += abs(ascensore['piano'] - start) + abs(start - end)
    ascensore['piano'] = end

def main():
    sr = {'piano' : 0, 'sp' : 0}
    cr = dict(sr) 
    
    with open('movimenti.txt') as file:
        for riga in file:
            parti = riga.strip().split()
            (start,end) = (int(parti[0]), int(parti[1]))
            aggiorna(sr, start, end)
            if end > start:
                aggiorna(cr, start, end)
                
    # stampa statistiche
    print(f'Ascensore senza risparmio, spostamenti = {sr['sp']}')
    print(f'Ascensore con risparmio, spostamenti = {cr['sp']}')
    
    
    
main()
        
    
