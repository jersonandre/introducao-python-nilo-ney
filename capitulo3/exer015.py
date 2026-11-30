#Escreva um programa para calcular a redução do tempo de vida de um fumante. 
#Pergunte a quantidade de cigarros fumados por dia e quan­tos anos ele já fumou. 
#Considere que um fumante perde 10 minutos de vida a cada cigarro, e calcule quantos dias de vida um fumante perderá. 
#Exiba o total em dias.

cigarrosDia = int(input("Cigarros por dia: "))
anosFumando = int(input("Anos fumando: "))

cigarrosAno = cigarrosDia * (anosFumando * 365)
print(f"Cigarros fumado por ano(s): {cigarrosAno}")

minutosVida = cigarrosAno * 10
print(f"Minutos de vida perdidos: {minutosVida}")

diasPerdidos = minutosVida / 1440
print(f"O fumante perderá {diasPerdidos:.2f} dias de vida")