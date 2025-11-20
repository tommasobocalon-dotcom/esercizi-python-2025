import json
import os
from datetime import datetime
ora = datetime.now()
ora_formattata = ora.strftime("%A %d %B %Y alle %H:%M")
print ("seleziona un' opzione: ")
print (" a) inserirsci nuovo alunno")
print(" b) visualizza alunni registrati")
print(" c) modifica dati alunno")
print (" d) elimina alunno")
print (" e) assegna compito a studente")
print(" f) Registra valutazione")
print(" g) visualizza compiti di uno studente")
print(" h) Visualizza statistiche alunno")
print(" i) Ranking alunni per media voti")
print(" j) Report compiti non completati")
print(" k) Salva dati (backup)")
print(" l) Carica dati")
print(" m) Visualizza menu")
print(" n) Esci")

domanda = input("che lettera usi?")
dizionario = {}
if domanda == "a" :
    dizionario["nome"] = input("nome: ")
    dizionario["cognome"] = input("cognome: ")
    dizionario["email"] = input("email: ")
    dizionario["matricola"] = input("matricola: ")
    print(f"{ora_formattata}✅ Alunno inserito con successo! ")
#if domanda == "b":