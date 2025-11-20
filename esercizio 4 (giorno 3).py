tentativi = 3
accesso = False
pin_corretto = 5545
while not accesso :
    pin = int(input("inserire pin"))
    if pin != pin_corretto :
        print ("PIN ERRATO ! tentativi rimasti ", tentativi)
        tentativi = tentativi - 1
        if tentativi <= 0 :
            print ("accesso negato")
            break
    elif pin == pin_corretto :
        print ("accesso sbloccato")
        break

    