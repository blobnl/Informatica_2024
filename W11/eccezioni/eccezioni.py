'''
GESTIONE DELLE ECCEZIONI

bocco
try:
    codice che può generare eccezioni
except xx:
    blocco di gestione delle eccezioni
    si possono elencare più eccezioni, la prima inrecettata viene gestita
    --> attenzione a gerarchia tra classi di eccezioni

'''
corretto = False
while not corretto:

    try:
        # possibile generazione di ValueError per errata conversione
        spesa = float(input("Spesa totale in euro: "))
        persone = int(input("Tra quante persone dividere la spesa? "))

        # possibile generazione di ZeroDivisionError
        quota = spesa / persone

        # istruzioni non eseguite in caso di errore
        print(f"Ogni persona deve pagare {quota:.2f} euro")
        
        corretto = True
    except ValueError as e:
        print(f"hai inserito un valore che non p un numero: {e}")
    except ZeroDivisionError:
        print(f"Non è possibile dividere la spesa per zero persone")


print("Fine del programma.")