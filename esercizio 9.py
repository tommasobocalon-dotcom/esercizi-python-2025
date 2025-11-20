from datetime import datetime
import os
import shutil
percorso_cartella_iniziale = "C:\\Users\\t.bocalon\Desktop\esercizi 17-11-25\dati_importati.txt"
with open (percorso_cartella_iniziale, "a") as file:
    file.write("---DATO IMPORTANTISSIMO---")
percorso_cartella= "C:\\Users\\t.bocalon\Desktop\esercizi 17-11-25\_nuova_cartella"
percorso_nuovo = os.path.join(percorso_cartella, "backup file")
os.makedirs(percorso_nuovo)
percorso_cartella_backup = "C:\\Users\/t.bocalon\Desktop\esercizi 17-11-25\_nuova_cartella\/backup file"

shutil.copy (percorso_cartella_iniziale, percorso_cartella_backup)
