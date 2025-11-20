valore_iniziale = 0
while  valore_iniziale == 0:
    numero_1 = (input("inserisci un nuemro (o exit per terminare)"))
    if numero_1 == "exit" :
        break
    num_1 = int(numero_1)
    numero_2 = (input("inserisci un nuemro (o exit per terminare)"))
    if numero_2 == "exit" :
        break
    num_2 = int(numero_2)
    operazione = input("inserisci un operazione (+, -, *, / )")
    risultato = (num_1, operazione, num_2)
    print( "risultato finale", risultato)

