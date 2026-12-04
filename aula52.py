# Resolução de problemas - Parte 24
# Dado um array array_legal. Definimos uma soma acumulada de um array como renningSum[i] = sum(array_legal[0] + array_legal[i])
# Retorne a soma acumulada de array_legal
# Explicação: A soma acumulada é obtida da seguinte forma: [1, 1+2, 1+2+3, 1+2+3+4]

# Forma reduzida
import itertools

array_legal = [1, 2, 3, 4]

print(list(itertools.accumulate(array_legal)))


# Forma estendida
array_bacana = [1, 2, 3, 4]
resultado_array = []

contador = 0

for numero in array_bacana:
    contador += numero
    resultado_array.append(contador)

print(resultado_array)