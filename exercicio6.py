numero = int(input("Fale um número: "))

numeroprimo = True

for i in range(2, numero):
    if numero % i == 0:
        numeroprimo = False

if numeroprimo and numero > 1:
    print("É primo")
else:
    print("Não é primo")
    print(" Os primeiros números primos são 2, 3, 5, 7, 11, 13, 17, 19, 23, 29.")