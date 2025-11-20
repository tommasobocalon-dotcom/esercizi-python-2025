import os
esegui_una_volta = False
fine = False
percorso = "C:\\Users\\t.bocalon\Desktop\esercizi 17-11-25\lista_spesa.txt"
while True:
    inserimento = input(f"inserisci lista della spesa (o fine per concludere)")
    if inserimento == "fine":
        break
    with open (percorso, "a") as file:
        file.write(f"{inserimento}\n")
