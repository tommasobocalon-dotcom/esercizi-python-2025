dizionario = {
    "mela" : "1,5",
    "banana" : "0,80",
    "pera" : "2,00"
}
print("dizionario iniziale", dizionario)

domanda= input("vuoi (modificare/aggiungere/rimuovere) qualcosa? ")
if domanda == "aggiungere":
    nome_frutto = input("nome frutto")
    prezzo_frutto = input(" prezzo frutto")
    dizionario[nome_frutto] = prezzo_frutto
    print("frutto aggiunto!")



if domanda == "modificare":
    modifica = input("cosa vuoi modificare: ")
    prezzo_modifica = input("che prezzo vuoi dare: ")
    dizionario[modifica] = prezzo_modifica
    print("frutto modificato")


if domanda == "rimuovere" :
    rimozione = input("cosa vuoi rimuovere")
    dizionario.__delitem__(rimozione)

print(dizionario)

