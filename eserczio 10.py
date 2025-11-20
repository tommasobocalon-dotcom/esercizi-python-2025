import csv
import json
percorso_file = "C:\\Users\\t.bocalon\Desktop\esercizi 17-11-25\/file.csv"
    
dizionario ={
    "persona_1" : {
        "nome" : "tommaso",
        "cognome" :"bocalon",
        "voto" :7,
    },
    "persona_2" : {
        "nome" : "Marco",
        "cognome" : "domeneghini",
        "voto" :8,
    },
    "persona_3" : {
         "nome" : "Aurora",
        "cognome" : "domeneghini",
        "voto_mate" : 6,
    }
}
with open (percorso_file, "w", newline="") as f:
    writer = csv.DictReader(f)
    writer.DictWriter(dizionario)

