#  O  aluno  guardou  100  moedas  no  banco  mágico que  rende  10%  ao  mês.
#  Pergunte  quantos  meses  ele  vai  deixar  o  dinheiro  lá  e  use  um for para calcular e mostrar o saldo atualizado mês a mês (juros compostos). 

tempo = int(input("Vai deixar essas moedas quantos meses no cofrinho mágico? "))
cofrinho = 100
for i in range (tempo):
    percentual = cofrinho / 10
    cofrinho += percentual

print(f"Nossa, você vai juntar muito dinheiro, vai ter {cofrinho} moedas no seu cofrinho.")