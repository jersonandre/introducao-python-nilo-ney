#Exercício 4.3
#Escreva um programa que leia três números e que imprima o maior e o menor.

num1 = int(input("1º Valor: "))
num2 = int(input("2º Valor: "))
num3 = int(input("3º Valor: "))

maior = num1
if num2 > num1 and num2 > num3:
  maior = num2
if num3 > num2 and num3 > num1:
  maior = num3

menor = num1
if num2 < num1 and num2 < num3:
  menor = num2
if num3 < num2 and num3 < num1:
  menor = num3

print(f"O maior valor digitado foi {maior}") 
print(f"O menor valor digitado foi {menor}") 

