# Programa 4.4: Cálculo da mensalidade de um plano de celular da operadora Tchau

plano = input("Tipo de plano: ")

if plano == "falo pouco":
  minPlanos = 100
  minExtra = 0.20
  preco = 50
if plano == "falo muito":
  minPlanos = 500
  minExtra = 0.15
  preco = 99
if plano != "falo pouco" and  plano != "falo muito":
  print(f"Plano Inexistente")

if plano == "falo pouco" or plano == "falo muito":
  minConsumidos  = int(input("Minutos consumidos: "))
  print("Total a pagar: ")
  print(f"Preço do plano: {preco:.2f}$")
  suplemento = 0
  if minConsumidos > minPlanos:
    suplemento = minExtra * (minConsumidos - minPlanos)
    print(f"Suplemento {suplemento:.2f}")
    print(f"Total {preco + suplemento:.2f}$")