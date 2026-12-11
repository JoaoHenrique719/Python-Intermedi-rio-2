#Peça um número n ao usuário. Use um for para desenhar uma escada no terminal usando o símbolo *.

n = int(input("Digite um número n: "))

for i in range(1, n + 1):
    print("*" * i)
