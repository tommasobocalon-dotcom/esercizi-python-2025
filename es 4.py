from datetime import datetime
ora_attuale = datetime.now()
data_formattata = ora_attuale.strftime("%A %d %B %Y alle %H:%M:%S")
with open ("log.txt", "a") as file:
    file.write(f" {data_formattata}, programma avviato")
    file.write(f"{data_formattata},utente ha inserito il nome: Mario  ")
    file.write(f"{data_formattata}, programma terminato")
    file.close

