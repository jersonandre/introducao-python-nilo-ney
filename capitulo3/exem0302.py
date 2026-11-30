#Exemplo 
#Tipo de dado String

nome = "Jerson André"

# Retorna o numero de caracteres na string nome => 12
print(len(nome))
print("\n")

#=> retorna o caractere  no indíce 2 da string nome => r
print(nome[2]) 
print("\n")

#=> Concatenação
nomeUsuario = "Judas"
print(nomeUsuario + " Iscariotes") 
print("X" + "-" * 10 + "X")

print("\n")
#=> Composição
idade = 33
valor = 1500
print(f'Nome: {nome}, Idade: {idade}, Valor: {valor:.2f}')

print("\n")
#Fatiamento
string = "Jerson André"

print(len(string))

print(string[10])

print(string[1:8])

print(string[7:])

print(string[:6])


print(string[:])

#Indices negativos

print(string[-2]) 

print(string[0:-2])

print(string[-2:7])

print(string[-3:-1])

#Passo
print(string[::2])

#Inversão 
print(string[::-1]) 
