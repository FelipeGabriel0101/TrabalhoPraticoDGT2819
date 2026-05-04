import time

lista = list()

with open("palavras.txt", encoding="utf-8") as f:
    conteudo = f.readlines()

for i in range(0, len(conteudo)):
    lista.append(conteudo[i].strip())

for i in range(0, len(lista) - 1):
    min = i
    for j in range(i + 1, len(lista)):
        if lista[j] < lista[min]:
            min = j
    
    lista[i], lista[min] = lista[min], lista[i]

arquivo = open("palavrasordenadas.txt", "a", encoding="utf-8")

for i in range(len(lista)):
    arquivo.write(f"{lista[i]}\n")

arquivo.close()