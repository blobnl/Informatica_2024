CHEATSHEET

QUESTION
Raccolta differenziata @m 100

TEXT

**Classifica dei materiali raccolti**

Il Comune registra le quantità di materiali raccolti in diverse zone della città. I dati sono contenuti nel file `raccolte.csv`: ogni riga descrive una raccolta, con tre campi separati da virgola:

- `zona`: nome della zona;
- `materiale`: tipo di materiale raccolto;
- `kg`: quantità raccolta, espressa come numero intero positivo.

Il file **non contiene intestazioni**. La stessa coppia zona-materiale può comparire in più righe, che rappresentano raccolte diverse. Il file contiene almeno una riga.

Scrivere un programma Python che legga `raccolte.csv`, calcoli per ogni materiale i **chilogrammi complessivi raccolti**, sommando i valori di tutte le righe relative a quel materiale, e stampi una **classifica di tutti i materiali** in ordine di quantità totale **decrescente**. A parità di quantità, i materiali possono comparire in **ordine qualsiasi**.

**Contenuto del file `raccolte.csv`:**

```
Centro,carta,8  
Nord,plastica,5  
Centro,vetro,4  
Sud,carta,7  
Nord,carta,10  
Centro,plastica,3  
Sud,plastica,6  
Nord,vetro,4  
Centro,carta,2  
Sud,carta,5  
Centro,organico,5  
Ovest,organico,3  
Ovest,carta,4  
```

**Output atteso:**

```
Materiali per peso totale:  
carta: 36  
plastica: 14  
vetro: 8  
organico: 8  
```

FILES
raccolte.csv
