# Peça ao professor para digitar uma nota de 0 a 1.
# Enquanto ele digitar um número inválido, o while deve prender o programa pedindo uma nta válida.



while True: 
    x = float(input("Querido professor, digite uma nota de 0 a 1:"))
    if x >= 0 and x <= 1:
        print("Nota registrada.")
        break
    else:
        print("Nota inválida, tente novamente.")