risposta_giusta= False
domanda = 1
while  not risposta_giusta :
    print ("domanda 1: qual'è la capitale d'italia? ")
    print ("A) Roma")
    print ("B) Milano")
    print ("C) Napoli")
    risposta = input("seglila risposta corretta")
    if risposta == "A":
        print ("risposta corretta")
    else :
        print ("risposta sbagliata")