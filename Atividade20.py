# Crie um programa que pede o preço de vários produtos usando while.
#  O caixa continua somando os preços até que o operador digite 0 (zeo). Quando digitar 0, o loop para e mostra o valor total de compra

produtoTotal = 0
while True:
    produto1 = float(input(f"Passe o produto: "))
    produto = produto1
    produto += produtoTotal

    produtoTotal = produto
    print(produtoTotal)
    if produto1 == 0:
        break