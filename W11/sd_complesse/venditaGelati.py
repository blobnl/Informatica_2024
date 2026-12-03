'''
Un file contiene le vendite annue 
di differenti gusti di gelato, in diversi negozi di una catena di gelaterie. 
Ciascuna riga rappresenta un gusto, ciascuna colonna rappresenta un negozio. 

vanilla:8580.0:7201.25:8900.0
chocolate:10225.25:9025.0:9505.0
rocky road:6700.1:5012.45:6011.0
strawberry:9285.15:8276.1:8705.0
cookie dough:7901.25:4267.0:7056.5

stampare una tabella riassuntiva che conti anche:
- incasso per negozio
- incassoper gusto

es: 
chocolate     10225.25  9025.0    9505.0  28755.25
cookie dough  7901.25   4267.0    7056.5  19224.75
rocky road    6700.1    5012.45   6011.0  17723.55
strawberry    9285.15   8276.1    8705.0  26266.25
vanilla       8580.0    7201.25   8900.0  24681.25
              42691.75  33781.8   40177.5 

'''
def leggiVendite(filename):
    vendite = {}
    with open(filename) as file:
        for riga in file:
            parti = riga.strip().split(':')
            gusto = parti[0]
            incassi = []
            for i in range(1,len(parti)):
                incassi.append(float(parti[i]))
            vendite[gusto] = incassi
    
    return vendite

def stampaVendite(incassi):
    incassiNegozi = [0] * len(list(incassi.values())[0])
    # per ogni gusto...
    for gusto in sorted(incassi):
        print(f'{gusto:20s}', end = '')
        for (idx, valore) in enumerate(incassi[gusto]):
            print(f'{valore:15.2f}', end = '')
            incassiNegozi[idx] += valore
        print(f'{sum(incassi[gusto]):15.2f}')
        
    # stampa vendite per negozio
    nome = ' '
    print(f'{nome:20s}', end = '')
    for valore in incassiNegozi:
        print(f'{valore:15.2f}', end = '')
    print()

def main():
    vendite = leggiVendite('icecream.txt')
    stampaVendite(vendite)
    
main()

