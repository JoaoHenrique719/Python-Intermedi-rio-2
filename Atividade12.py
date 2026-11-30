# Crie uma senha secreta. Use uum laço while que peça a senha ao usuário repetidamente. Enquanto ele errar, mostre "Senha Incorreta, tente novamente". Quandi aertar, encerre o loop w mostre "Cofre aberto"

senha = 29062010

print("Digite a senha:")
while True:
    x = int(input("."))
    if x == senha:
        print("Senha Correta!")
        break

    else:
        print("Senha incorreta, tente novamente.")