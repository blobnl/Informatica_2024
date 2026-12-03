'''
modulo random per gestione numeri casuali:

- numeri float:
    random() / uniform(a,b)
- numeri interi:
    randint()
- liste: 
    shuffle(l) per creare permutazione
    sample(l, k = xx) per estrarre sottoinsieme casuale senza ripetizioni
    choice(l) -> per selezionare un elemento casuale dalla lista


'''

from random import *

# for i in range(5):
#     valore = randint(1,6)
#     print(valore)
    
# mazzo = list(range(1,14)) * 4
# print(mazzo)
# shuffle(mazzo)
# print(mazzo)

gesti = ['sasso', 'carta', 'forbice']
valori = [1,2,3,4,5,6,7,8,9]

# for i in range(5):
#     gesto = choice(gesti)
    # print(gesto)
    
for i in range(5):
    sottoinsieme = sample(valori, k = 4)
    print(sottoinsieme)
