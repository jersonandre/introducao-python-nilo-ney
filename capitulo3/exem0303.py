#Entrada de dados

idade = input("Digite a sua idade: ")
print(f'Você está com {idade} anos.')

nome = input("Digite seu nome:") 
print(f"Você digitou {nome}")
print(f"Olá, {nome}!")

#Conversão de tipos
anos = int(input("Anos de serviço: "))
valor_por_ano = float(input("Valor por ano: "))

bônus = anos * valor_por_ano
print(f"Bônus de R$ {bônus:.2f}" )