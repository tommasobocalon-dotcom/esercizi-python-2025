
nome = input("inserisci un nome")
colore = input("inserisci colore preferito")
animale = input("inserisci animale preferito")
sport = input("inserisci sportpreferito")

dizionario={
    "nome" : nome,
    "colore" : colore,
    "animale" : animale,
    "sport" : sport,
}

print(dizionario)

print("nome", dizionario["nome"])
print("colore", dizionario["colore"])
print("animale", dizionario["animale"])
print("sport", dizionario["sport"])
