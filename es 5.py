import json
studenti = [
    {"nome": "Mario", "voto": 8},
    {"nome": "Luigi", "voto": 9},
    {"nome": "Anna", "voto": 7}
]
stringa_json = json.dumps(studenti)
with open("studneti.json", "w") as file_json:
    file_json.write(stringa_json)
print("lista salvata in studenti.json")