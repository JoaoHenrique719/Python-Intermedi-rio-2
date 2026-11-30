#Use um for de 1 até 20. dentro do loop, use um if com operador  de resto para imprimir na tela apenas os números  pares.

x = 0
for i in range (0, 21):
    y = x & 2
    if y == 0:
        print(x)
    
    x += 1