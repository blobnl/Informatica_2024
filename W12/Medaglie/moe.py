import operator

def calcolaMOE(posizione):
    lut = [1, 0.1, 0.05]
    posizione = int(posizione)
    if posizione >= 4:
        return 0
    else:
        return lut[posizione - 1] 
    

def leggiRisultati(filename):
    risultati = {}
    with open(filename) as file:
        for line in file:
            parti = line.strip().split()
            (nazione, MOE) = (parti[2], calcolaMOE(parti[3]))
            
            risultati[nazione] = risultati.get(nazione, 0) + MOE
            
    return risultati

def main():
    risultati = leggiRisultati('nazioni.txt')
    print('Medaglie d’oro equivalenti:')
    
    posizione = 1
    for (nazione, MOE) in sorted(risultati.items(), key = operator.itemgetter(1), reverse = True):
        print(f'{posizione:8d}) {nazione} {MOE:.2f}')
        posizione += 1
        
main()
    