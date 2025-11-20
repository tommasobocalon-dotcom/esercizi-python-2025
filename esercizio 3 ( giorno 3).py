somma = 0
numero = False
while not numero :
    inseririe_numero = int(input("inserire numero"))
    if inseririe_numero >= 0 :
       somma = somma + inseririe_numero
    if inseririe_numero < 0 :
        print (somma)
        break
    