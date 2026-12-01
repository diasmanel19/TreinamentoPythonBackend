# Resolução de problemas - Parte 23
# Dado um array inteiro array_legal, retorne verdadeiro se algum valor aparecer pelo menos duas vezes no array
# E retorne false se cada elemento for distinto

from collections import Counter


array_legal = [4, 7, 2, 9, 7, 5, 2]

quantidade = Counter(array_legal)

for numero in quantidade:
    if quantidade[numero] != 1:
        print("Verdadeiro")
        break
else:
    print("Falso")