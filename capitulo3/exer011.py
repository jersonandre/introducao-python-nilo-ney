#Exercício 11
#Faça um programa que solicite o preço de uma mercadoria e o
#percentual de desconto. Exiba o valor do desconto e o preço a pagar.

preco = float(input("\nPreço do produto: "))
porcentualDesconto = int(input("Porcentual de desconto: "))

valorDesconto = (preco * porcentualDesconto) / 100
print(f"Valor de desconto: {valorDesconto:.2f}$.")

precoPagar = (preco - valorDesconto)
print(f"Preço a Pagar: {precoPagar:.2f}$")