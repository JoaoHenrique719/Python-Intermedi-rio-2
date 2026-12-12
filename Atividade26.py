#   A  famosa  sequência  matemática  da  natureza  (0,  1,  1, 2,  3,  5,  8,  13...),
#   onde  o  próximo  número  é  sempre  a  soma  dos  dois  anteriores.
#   Peça um número N e use um for para gerar os primeiros N termos dessa sequência. 

x =  0
y = 1
N = int(input("Escreva o valor N para aplicarmos o Fibonacci: "))
for i in range (N):
    print(x)

    x += y
    
    