import os
import json
cartella_path_os = "mie dati"
if os.path.exists(cartella_path_os):
    print(f" {cartella_path_os} la cartella esiste ")
else:
    print(f" {cartella_path_os} la cartella non esiste ")
    domanda = input("vuoi crearla 's/n': ")
    percorso_cartella=("C:\\Users\t.bocalon\Desktop\esercizi 17-11-25")
    percorso_nuovo = os.path.join(percorso_cartella, "nuova cartella")
    os.makedirs(percorso_nuovo)
    
    
   
    
