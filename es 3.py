prodotto = input("nome prodotto: ")
prezzo = input ("il prezzo: ")
prezzo_n = int(prezzo)
voto_qualita = input("voto di qualita (1-5): ")
vot_qualita = int(voto_qualita)
disponibilita = input ("(si) (no): ")
if vot_qualita == 1 or vot_qualita == 2 :
    risultato = prezzo
    print (risultato)

if vot_qualita == 3 :
    risultato = ( prezzo_n - (prezzo_n*5/100))
    print (risultato)

if vot_qualita == 4 :
    risultato = ( prezzo_n - (prezzo_n*10/100))
    print (risultato)

if vot_qualita == 5 :
    risultato = ( prezzo_n - (prezzo_n*15/100))
    print (risultato)

if risultato <= 20 :
    print("è conveniente")
else:
    print("non è conveniente")

if vot_qualita >= 3 and disponibilita == "si" and prezzo_n <= 20 :
    print("Acquista")
if disponibilita == "si" and prezzo_n > 20 :
    print("troppo caro")
if vot_qualita < 3  and disponibilita == "si":
    print("qualità insufficente")
if disponibilita == "no" :
    print("non disponibile")