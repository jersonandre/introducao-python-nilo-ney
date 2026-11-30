#Escreva um programa que pergunte a quantidade de km percor­ridos por um carro alugado pelo usuário, 
#assim como a quantidade de dias pelos quais o carro foi alugado. 
#Calcule o preço a pagar, sabendo que o carro custa R$ 60 por dia e R$ 0,15 por km rodado.

distanciaPercorrida = float(input("Distância Percorrida (Km): "))
qtdDiasAluguel = float(input("Número de dias alugado: "))

totalPagar = ((60 * qtdDiasAluguel) + (0.15 * distanciaPercorrida))

print(f"Total: {totalPagar:.2f}$")