import operator

def leggiPartite(filename):
    giocatori = []
    with open(filename) as file:
        for line in file:
            parts = line.strip().split(';')
            punti = []
            for punto in parts[2:]:
                punti.append(int(punto))
                
            somma = sum(punti)
            ctr10 = punti.count(10)
            ctr0 = punti.count(0)
        
            giocatori.append({"nome": parts[0], 
                'cognome' : parts[1],
                "punti": somma,
                    "10": ctr10,
                    "0": ctr0})
            
    return giocatori


def main():
    giocatori = leggiPartite('bowling.txt')
    
    for p in sorted(giocatori, key = operator.itemgetter('punti'), reverse = True):
        print(f'{p["nome"]:15s}{p["cognome"]:15s}{p["punti"]:5d}')
        
    max10 = max(giocatori, key = operator.itemgetter('10'))
    print(f'{max10["nome"]} {max10["cognome"]} ha abbattuto tutti i birilli {max10["10"]} volta/e')
    
    max0 = max(giocatori, key = operator.itemgetter('0'))
    print(f'{max0["nome"]} {max0["cognome"]} ha mancato tutti i birilli {max0["0"]} volta/e')
    
main()
    