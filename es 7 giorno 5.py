lista = []
voti = int(input("quanti voti vuoi inserire? "))
i = 0
for i in range (voti) :
  numero = int(input("inserire voto"))
  lista.append (numero)
print(lista)
print (max(lista))
print(min(lista))
somma_numeri = sum(lista)
media = (somma_numeri / voti)
print (media)

  