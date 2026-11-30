#Exercício 10
#Faça um programa que calcule o aumento de um salário. 
#Ele deve solicitar o valor do salário e a porcentagem do aumento. 
#Exiba o valor do aumento e do novo salário.

salario = float(input(f"\nSalário atual: "))
porcentagem = int(input(f"Porcentagem: "))

aumento = (salario * porcentagem) / 100
print(f"Valor de aumento: {aumento:.2f}$.")

novoSalario = (aumento + salario)
print(f"Novo Salário: {novoSalario:.2f}$")