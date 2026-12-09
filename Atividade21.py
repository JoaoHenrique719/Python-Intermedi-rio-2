# O herói tem 100 de vida e o goblin tem 80. Crie um loop whle que dure enquantos amos estiverem vivos. A cada turno, peça para o jogador
# escolher: 1-atacar ou 2-curar. O goblin ataca tirando 12 de vida. Mostre quem venceu a luta.

heroi = 100
goblin = 80

print("O héroi encontrou um goblin, lute com ele pela sua vida.")
while True:
    acao = input("opçãos: 1 - atacar  2 - curar")
    if acao == 1:
        print("O herói ataca, tirando 15 de vida do goblin.")
        goblin -= 15

        heroi -= 12
        print(f"O goblin atacou, deixando o herói com {heroi} de vida")

    elif acao == 2:
        print("O herói se cura, recuperando 10 de vida.")
        heroi += 10

        heroi -= 12
        print(f"O goblin atacou, deixando o herói com {heroi} de vida")

        if heroi <= 0:
            print("O herói foi derrotado.")
            break

        elif goblin <= 0:
            print("O herói derrotou o goblin!")
            break