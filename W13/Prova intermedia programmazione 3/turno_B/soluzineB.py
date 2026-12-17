'''


'''

import operator
import csv

def leggiFileStudenti(filename):
    studenti = {}
    with open(filename, 'r', encoding = 'utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            (studente, argomento, voto) = (row[0], row[1], int(row[2]))
            if voto >= 6:
                if studente in studenti:
                    studenti[studente].add(argomento)
                else:
                    studenti[studente] = {argomento}

    # print(studenti)
    return studenti


def main():
    studenti = leggiFileStudenti('quiz.csv')
    filtrati = []
    for (studente, argomenti) in studenti.items():
        if len(argomenti) >= 2:
            filtrati.append((studente, len(argomenti)))

    print('Studenti con almeno due argomenti superati:')
    for (studente, n_esami) in sorted(filtrati, key = operator.itemgetter(0)):
        print(f'{studente}: {n_esami}')


main()