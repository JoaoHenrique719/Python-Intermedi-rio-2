#peça ao usuário para digitar uma palavra.
#Use um for letra in palavra: para imprimir cada letra da palavra em uma linha separada, contando quantas letras 'a' existem nela.

palavra = input("Digite uma palavra: ")

contador = 0

for letra in palavra:
    print(letra)
    if letra.lower() == 'a':
        contador += 1

print(f"A letra 'a' aparece {contador} vez(es) na palavra.")
