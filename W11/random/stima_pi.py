'''
uso di numeri casuali per stimare elementi/fenomeni

Esempio: stima di pi

rapporto tra area quadrato centrato in origine e lato 2 
e area cerchio inscritto:

A_q = lato * lato = 4
A_c = r * r * pi = pi

==> A_c / A_q = pi / 4

l'area del cerchio non la posso calcolare, e quindi
neanche il valore del rapporto

==> lo posso stimare:
1. genero punti casuali nel quadrato
2. conto quanti punti si trovano ANCHE nel cerchio
3. il rapprto tra i due numeri è una stima
    del rapporto tra aree...

'''

from random import *
from math import *

N = 1000000

N_c = 0
for i in range(N):
    x = uniform(-1,1)
    y = uniform(-1,1)
    dist = sqrt(x**2 + y**2)
    if dist < 1:
        N_c += 1
        
pi_est = 4 * N_c / N
print(f'PI estimate = {pi_est}')