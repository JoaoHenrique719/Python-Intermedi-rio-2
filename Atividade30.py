#Crie  um  sistema  completo de máquina de fliperama usando while True:. 
Ficha = 5

while True:
    loop = 1

    print(f"Menu:\n")
    print(f" 1 - Corrida(Uma ficha). \n","2 - Boxe(Duas Fichas).\n", "3 - Comprar mais fichas.\n", "4 - Sair.\n")
    jogo = int(input("Qual jogo deseja jogar: "))
    if jogo == 1 and Ficha > 0:
        Ficha -= 1
        for i in range (3):
            print(f"Fase {loop}!")
            loop += 1
    elif jogo == 1 and Ficha == 0:
        print("Fichas insuficientes, compre mais e volte aqui.")

    if jogo == 2 and Ficha > 1:
        Ficha -= 1
        for i in range (3):
            print(f"Fase {loop}1")
            loop += 1
    elif jogo == 2 and (Ficha == 1 or Ficha == 0):
        print("Fichas insuficientes, compre mais e volte aqui.")

    if jogo == 3:
        fichas = int(input("Olá, deseja quantas fichas? "))

        Ficha += fichas

    if jogo == 4:
        print("Muito obrigado por vir jogar conosco, volte sempre!")
        break
