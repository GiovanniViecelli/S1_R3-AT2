numeros = []

for i in range(3):#o 3, é para coletar a informação "Fale um numero:" 3 vezes23

    n = int(input("Fale um número: "))
    numeros.append(n)

print("O numero maior é:", max(numeros))
print("O numero menor é:", min(numeros))
