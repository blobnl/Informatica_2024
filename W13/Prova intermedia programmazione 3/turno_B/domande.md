CHEATSHEET

QUESTION
Risultati di un quiz @m 100

TEXT

**Studenti che hanno superato almeno due argomenti**

Un quiz ha più argomenti e ciascuno studente può svolgere più tentativi, anche sullo stesso argomento. I risultati si trovano nel file `quiz.csv`, nel quale ogni riga contiene tre campi separati da virgola:

- `studente`: nome dello studente;
- `argomento`: argomento del tentativo;
- `punti`: punteggio ottenuto, numero intero da 0 a 10.

Il file **non contiene intestazioni** e contiene almeno una riga. Due righe con lo stesso studente e argomento rappresentano due tentativi distinti.

Uno studente **supera un argomento** se ottiene **almeno 6 punti in almeno un tentativo** relativo a quell'argomento. Anche se supera più volte lo stesso argomento, questo deve essere contato **una sola volta**.

Scrivere un programma Python che legga `quiz.csv` e stampi, in **ordine alfabetico**, gli studenti che hanno superato **almeno due argomenti diversi**, indicando per ognuno il numero di argomenti superati. Se nessuno soddisfa il requisito, stampare soltanto la riga di intestazione dell'output.



**Contenuto del file `quiz.csv`:**

```
Anna,logica,8  
Luca,python,5  
Sara,logica,7  
Anna,python,6  
Luca,logica,4  
Marta,python,9  
Sara,python,3  
Anna,logica,9  
Luca,reti,8  
Marta,reti,7  
Sara,reti,5  
Marta,logica,10  
Paolo,python,7  
Paolo,reti,6  
Sara,reti,5  
```

**Output atteso:**

```
Studenti con almeno due argomenti superati:  
Anna: 2  
Marta: 3  
Paolo: 2  
```

FILES
quiz.csv
