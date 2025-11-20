def calcolatrice (numero_1, numero_2, operazione):
    if operazione == "+":
        return numero_1 + numero_2
    elif operazione == "-":
        return numero_1 - numero_2
    elif operazione == "*":
        return numero_1 * numero_2
    elif operazione == "/":
        return numero_1 / numero_2
        
numero_1 = int(input("inserisci il primo numero"))
numero_2 = int(input("inserisci il secondo numero"))
operazione = input("inserisci che operatore logico vuoi usare tra (+, -, *, /)")
print(calcolatrice(numero_1, numero_2, operazione))           




    




