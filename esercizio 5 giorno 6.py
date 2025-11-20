dizionario ={
    "Tommaso" : {
        "età" : "18",
        "voto_ita" :9,
        "voto_mate" :7,
    },
    "Alberto" : {
        "età" : "21",
        "voto_ita" : 7,
        "voto_mate" :8,
    },
    "Marco" : {
         "età" : "15",
        "voto_ita" : 6,
        "voto_mate" : 6,
    }
}
dati= dizionario

studente = input("quale studente vuoi visualizzare (Tommaso/Alberto/Marco)? ")
if studente == "Tommaso":
    print(dati["Tommaso"])
    print(f"la media e: { (dati["Tommaso"]["voto_ita"]+ dati["Tommaso"]["voto_mate"])/2}")
    
if studente == "Alberto":
    print(dati["Alberto"])
    print(f"la media e: { (dati["Alberto"]["voto_ita"]+ dati["Alberto"]["voto_mate"])/2}")
if studente == "Marco":
    print(dati["Marco"])
    print(f"la media e: { (dati["Marco"]["voto_ita"]+ dati["Marco"]["voto_mate"])/2}")

 

