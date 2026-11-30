#Exercício 9
#Escreva um programa que leia a quantidade de dias, horas, minu­
#tos e segundos do usuário. Calcule o total em segundos.

quantidadeDias = int(input("Dias: "))
quantidadeHoras = int(input("Horas: "))
quantidadeMinutos = int(input("Minutos: "))
quantidadeSegundos = int(input("Segundos: "))

totalSegundo = (quantidadeDias * 86400) + (quantidadeHoras * 3600) + (quantidadeMinutos * 60) + quantidadeSegundos
print(f"Total em segundos: {totalSegundo} segundos.")