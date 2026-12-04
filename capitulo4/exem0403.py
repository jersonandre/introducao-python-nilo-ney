# Programa 4 .3 : Cálculo do Imposto de Renda

salario = float(input("Salário: "))
base = salario
imposto = 0

if base > 3000:
  imposto = imposto + ((base - 3000) * 0.35)
if base > 1000:
  imposto = imposto + ((base - 1000) * 0.20)
print(f"Salário: {salario:.2f}$\nImposto a pagar: {imposto:.2f}$")
