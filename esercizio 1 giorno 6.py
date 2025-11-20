dizionario =  {
"nome": "Tommaso",
"età" : "19 anni",
"città" : "Casale sul sile",
"professione" : " Rugbista",
}

print(dizionario)
informazione = input("quale informazione vuoi? ")
if informazione == "nome" or "età" or "città" or "città":
    print("risultato", dizionario[informazione])

    