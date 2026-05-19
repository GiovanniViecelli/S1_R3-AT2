Lista = [5, 7, 2, 9, 4, 1, 3]
print(len(Lista))
maior = Lista[0]
for i in Lista:
    if i > maior:
        maior = i

print(maior)

menor = Lista[0]

for i in Lista:
    if i < menor:
        menor = i

print(menor)

soma = 0

for i in Lista:
    soma = soma + i

print(soma)

crescente = Lista.copy()
crescente.sort()

print(crescente)

decrescente = Lista.copy()
decrescente.sort(reverse=True)#o sort serve para deixar os elementos da lsita em ordem.

print(decrescente)