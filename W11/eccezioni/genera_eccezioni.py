'''
Sollevare un’eccezione con raise
- Una funzione può segnalare che un argomento non rispetta le sue condizioni.
- Per esempio, rifiutare un numero minore o uguale a zero con raise ValueError(...).
- Distinguere chi rileva il problema da chi decide come comunicarlo all’utente.


'''

def volumeCubo(lato):
    # calcolare volume
    # cosa succede se il lato è <= 0?
    # if lato <= 0:
    #     return 0
    
    if lato <= 0:
        raise ValueError
    
    volume = lato ** 3
    return volume



def main():
    corretto = False
    while not corretto:
        try:
            lato = float(input("inserire valore lato cubo: "))
            print(f'Il volume di un cubo con lato {lato} è {volumeCubo(lato)}')
            corretto = True

        except Exception as e:
            print("Si è generato un errore: ", e)
        
main()