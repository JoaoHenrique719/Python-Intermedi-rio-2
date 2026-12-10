#Defina um número secreto no código. Crie um while onde o jogador tenta adivinhar .
#Se o cute for maior que 42, diga "Chutou alto! Tente um menor.". Se for menor, diga " Chutou baixo! Tente um maior". Conte quantas tentativas ele precisou até acertar!

chuteIdeal = 42
tentativa = 0

while True:
    chute = int(input("Digite a força do chute: "))

    if chute < chuteIdeal:
        print("O chute foi muito fraco, tente mais forte.")
        tentativa += 1

    elif chute > chuteIdeal:
        print("O chute foi muito forte, tente mais fraco.")
        tentativa += 1

    else:
        print(f"O chute foi perfeito, foram {tentativa} tentativas até o acerto.")
        break