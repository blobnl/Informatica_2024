# Medaglie d’oro equivalenti

Il comitato olimpico vuole dotarsi di un programma in grado di analizzare lo stato del medagliere e di **individuare la classifica delle nazioni** secondo un nuovo sistema di punteggio, basato sul concetto di **medaglia d’oro equivalente**.

Il punteggio viene calcolato come segue:

- Ogni medaglia **d’oro** vale **1 punto**.
- Ogni medaglia **d’argento** vale **0,10 punti**: servono dieci argenti per ottenere una medaglia d’oro equivalente.
- Ogni medaglia **di bronzo** vale **0,05 punti**: servono venti bronzi per ottenere una medaglia d’oro equivalente.
- I piazzamenti dal quarto posto in poi valgono **0 punti**.

## Dati di ingresso

Il programma legge da un file di testo i risultati di tutte le gare. Ogni riga contiene quattro campi separati da spazi, nel seguente formato:

```
<codice_gara> <codice_atleta> <codice_nazione> <posizione_in_classifica>
```

La posizione in classifica è un intero positivo: 1 indica la medaglia d’oro, 2 quella d’argento e 3 quella di bronzo.

## Risultato richiesto

Scrivere un programma che calcoli, per ciascuna nazione presente nel file, il totale delle medaglie d’oro equivalenti conquistate e stampi la classifica in **ordine decrescente di punteggio**.

La stampa deve riportare la posizione in classifica, il codice della nazione e il punteggio con **due cifre decimali**. Devono comparire anche le nazioni che non hanno conquistato medaglie, con punteggio `0.00`.

In caso di parità di punteggio, non è richiesto un ordine specifico tra le nazioni a pari merito. La numerazione delle righe della classifica è progressiva, come nell’esempio.

## Esempio di input

```
JUMPA A2323BB123 ITA 3
SOCCE BB23234A12 BRA 1
JUMPA AJKHGF65TY USA 1
JUMPA JKI7HTYGRT FRA 2
SOCCE 78JUYGHTY6 ITA 3
SOCCE JKHTYFRGTY ESP 2
JUMPA XCBFGHD67Y ESP 4
BASKE XCBFGHD67Y USA 1
SOCCE HJKIUOIUJH POR 4
BASKE VBGFTREDJU GRE 3
BASKE 8IK9765GHY CRO 2
BASKE KJ8UKILKJH ESP 4
SOFTB B5523BB123 ITA 3
```

## Output corrispondente

```
Medaglie d’oro equivalenti:
   1) USA 2.00
   2) BRA 1.00
   3) ITA 0.15
   4) FRA 0.10
   5) ESP 0.10
   6) CRO 0.10
   7) GRE 0.05
   8) POR 0.00
```
