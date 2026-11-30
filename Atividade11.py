#Peça ao usuário para digitar um número inteiro. Use um laço for com range (1, 11) para imprimir a tabuada completa desse número.

x = int(input("Digite um número para ver a tabuada dele:"))
y = 1
for i in range(1, 11):
    print(x * y)
    y += 1