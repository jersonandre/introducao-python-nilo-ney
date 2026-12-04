#Escreva um programa que pergunte a velocidade do carro de um usuário. 
#Caso ultrapasse 80 km/h, exiba uma mensagem dizendo que o usuá­rio foi multado. 
#Nesse caso, exiba o valor da multa, cobrando R$ 5 por km acima de 80 km/h.

velCarro = float(input("Velocidade: "))
if velCarro > 80:
  print("Condutor Multado!")
  multa = (velCarro - 80) * 5
  print(f"Valor da Multa: {multa:.2f}$")
if velCarro <= 80: 
    print("Sua velocidade está ok, boa viagem!")

    
