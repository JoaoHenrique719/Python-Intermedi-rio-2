# O herói começa com energia = 100. Crie um while que rode enquanto a energia for maior que 0.
# A cada volta, pergunte se o herói quer "Correr" ou"pular. Quando a energia acabar "O herói desmaiou de cansaço."

Stamina = 100

while Stamina > 0:
    acao = int(input("O herói deseja correr(1) ou pular(2)?"))

    if acao == 1:
        print("O herói começou a correr!")
        Stamina -= 20

    elif acao == 2:
        print("O herói deu um salto!")
        Stamina -= 15


    else:
        print("O herói continua caminhando.")
print("Herói desmaiou de cansaço")