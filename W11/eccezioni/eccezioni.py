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

# possibile generazione di ValueError per errata conversione
spesa = float(input("Spesa totale in euro: "))
persone = int(input("Tra quante persone dividere la spesa? "))

# possibile generazione di ZeroDivisionError
quota = spesa / persone

# istruzioni non eseguite in caso di errore
print(f"Ogni persona deve pagare {quota:.2f} euro")


print("Fine del programma.")