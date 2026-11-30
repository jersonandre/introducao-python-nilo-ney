#Escreva um programa que calcule o tempo de uma viagem de carro.
#Pergunte a distância a percorrer e a velocidade média esperada para a viagem.

distancia = float(input("Distância em Km: "))
velocidade = float(input("Velocidade em  Km/h: "))

tempo = distancia / velocidade

print(f"O tempo estimado é de {tempo:.2f} horas")