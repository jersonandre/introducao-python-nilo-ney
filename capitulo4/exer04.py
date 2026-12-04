#Escreva um programa que pergunte o salário do funcionário e calcule o valor do aumento. 
#Para salários superiores a RS 1.250, calcule um aumento de 10%. Para os inferiores ou iguais, de 15%.

salarioFuncionario = float(input("Salário: "))
porcentagem = 0.15
if salarioFuncionario > 1250: 
  porcentagem = 0.10
valorAumento = (salarioFuncionario * porcentagem)
print(f"Valor de aumento: {valorAumento:.2f}$")