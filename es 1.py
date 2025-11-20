anni = input ( "quanti anni hai?" )



if int(anni) <= 12 :
    print ("sei bambino")

if int(anni) >= 13 and int(anni) <= 19 :
    print ("sei adolescente")

if int(anni) >= 20 and int(anni) <= 64 :
    print ("sei adulto")

if int(anni) >= 65 :
    print ("sei anziano")