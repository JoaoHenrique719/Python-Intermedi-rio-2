#Melhore o exercício do cofre.
#  Agora o usuário tem no máximo 3 tentativas para acertar para acertar, o laço imprime "cartão bloqueado! Chamando guardas"

senha = 29062010
contador = 3
print("Digite a senha:")
while True:
    x = int(input("."))
    if x == senha:
        print("Senha Correta!")
        break

    else:
        print("Senha incorreta, tente novamente.")
        contador -= 1

        if contador == 0:
            print("Senha errada muitas vezes, queimando conteúdo do cofre.")
            break
