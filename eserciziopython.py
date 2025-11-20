eta=int(input("iserisci l'età: "))
if eta < 6 :
    print("è gratis")
elif eta > 6 and eta < 12 :
    print ("Bambino 5 euro")
elif eta > 12 and eta < 65 :
    print("Adulto 10 euro")
else :
    print ("Anziano 6 euro")
