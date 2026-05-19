nome = input("Me fale um nome para eu imprimir letra por letra em linhas diferentes: ")

texto = ""

for letra in nome:
    texto = texto + letra
    print(texto)