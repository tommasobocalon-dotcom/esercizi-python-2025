dizionario = {
    "matematica" : 8,
    "inglese" : 6,
    "italiano" : 4,
    "storia" : 7,
    "scienza" : 9,
}
print("i voti sono: ")
for x in dizionario:
    print( dizionario[x])
valori = dizionario.values()
somma_valori = sum(valori)
numero_valori = len(valori)
media = somma_valori / numero_valori
print ("la media è: ", media)
materia_migliore = max(dizionario)
materia_peggiore = min(dizionario)
print("il voto minimo è: ", materia_peggiore)
print("il voto migliore è: ", materia_migliore)