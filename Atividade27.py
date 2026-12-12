#  O  elevador  começa  no  andar  0. Crie  um  menu  em  while  perguntando  para  qual  andar  o  usuário  quer  ir  (ou  -1  para sair).
#   Use  um  laço  for  interno  para  simular  o  elevador  passando  andar  por  andar (subindo ou descendo) até chegar no destino escolhido! 

elevator = 1
while True:
    andar = int(input("Para qual andar, senhor? "))

    for i in range(andar):
        print(elevator)
        elevator += 1

    if andar == -1:
        break