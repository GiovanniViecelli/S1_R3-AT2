nome = input("Nome: ")

while len(nome) <= 3:
    nome = input("Nome: ")

idade = int(input("Idade: "))

while idade < 0 or idade > 150:
    idade = int(input("Idade: "))

salario = float(input("Salário: "))

while salario <= 0:
    salario = float(input("Salário: "))

sexo = input("Sexo: ")

while sexo != "f" and sexo != "m":
    sexo = input("Sexo: ")

estado = input("Estado civil: ")

while estado != "s" and estado != "c" and estado != "v" and estado != "d":
    estado = input("Estado civil: ")

print("Ok, tudo de acordo com os requisitos de informação.")