# Na  matemática,  o  fatorial  de  5  (5!)  é  5  x  4  x  3  x  2  x  1  =  120.
# Peça  um  número  positivo  ao  usuário  e  use  um  laço  (for  ou  while)  para  calcular  e mostrar o fatorial dele.

n = int(input("Digite um valor, e vamos fatorar ele!! "))
y = 1
for i in range (2, n + 1):
   y *= i


print (y)

# def fatorial(n: int) -> int:
#   resultado = 1
#   for i in range(2, n + 1):
#     resultado *= i
#   return resultado


# print(fatorial(5))