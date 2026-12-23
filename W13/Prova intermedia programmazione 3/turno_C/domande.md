CHEATSHEET

QUESTION
Attività del centro culturale @m 100

TEXT

**Classifica delle attività per durata media**

Un centro culturale registra le partecipazioni dei visitatori a diversi tipi di attività, ad esempio `laboratorio`, `seminario` e `visita`. Il file `attivita.csv` contiene una riga per ogni partecipazione, con tre campi separati da virgola:

- `persona`: nome della persona;
- `attività`: tipo di attività eseguita;
- `ore`: durata della partecipazione, numero intero positivo.

Il file **non contiene intestazioni** e contiene almeno una riga. E' possibile che la stessa persona faccia attività diverse, ed eventualmente anche più volte la stessa attività.

Scrivere un programma Python che legga `attivita.csv` e calcoli, per ciascun tipo di attività, la **durata media per partecipazione (in ore)**.

Stampare una **classifica dei tipi di attività** in ordine di durata media **decrescente**. Ogni media deve essere stampata con **una cifra decimale**.



**Contenuto del file `attivita.csv`:**

```
Anna,laboratorio,2  
Bruno,visita,1  
Carla,seminario,3  
Anna,seminario,4  
Diego,laboratorio,3  
Bruno,seminario,2  
Carla,laboratorio,2  
Eva,visita,4  
Anna,visita,1  
Diego,visita,2  
Eva,seminario,3  
Bruno,laboratorio,4  
Carla,visita,1  
Giorgio,laboratorio,3  
Giorgio,seminario,1  
```

**Output atteso:**

```
Durata media per attivita:  
laboratorio: 2.8  
seminario: 2.6  
visita: 1.8  
```

FILES
attivita.csv
