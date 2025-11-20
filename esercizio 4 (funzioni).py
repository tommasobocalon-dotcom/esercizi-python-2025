numeri_chiesti = int(input("inserisci almeno 2 numeri: "))
numero_2 = int(input("inserisci 2 nuemro: "))
def somma_numeri (*nuemri):
    totale = 0
    for nuemro in nuemri:
        totale = numeri_chiesti + numero_2
        return totale
print(somma_numeri(numeri_chiesti, numero_2))