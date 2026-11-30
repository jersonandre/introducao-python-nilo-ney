# Escreva um programa que converta uma temperatura digitada em °C em °F.
# A fórmula para essa conversão é: F = ((9 * C) / 5) + 32

tempCelcius = float(input("Temperatura em Celcius (Cº): "))

tempFahrenheit = ((9 * tempCelcius) / 5) + 32

print(f"Temperatura em Fahrenheit: {tempFahrenheit:.2f}Fº")
