# Crie um simulaor de relógio usando dois laços for (um dentro do outro). O laço de fora conta as horas de 0 a 2, e o laço de dentro conta os minutos de 0 a 59. Imprima no formato 00:01, 00:02 ... até 02,59.
hora = -1
for i in range (3):
    hora += 1
    minuto = -1

    for i in range (60):
        minuto += 1
        print(hora, ":", minuto)