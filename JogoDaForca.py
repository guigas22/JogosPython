import os

def limpar_sistema():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

forca = []
letras_acertadas = []
erros = 0
acertos = 0
tentativas = 0
print("Bem-Vindo Jogador 1!")
palavra_forca = input("Informe a palavra que deseja colocar na forca: ")

for i in range(len(palavra_forca)):
    forca.append(palavra_forca[i].upper())

limpar_sistema()

print("Bem-Vindo Jogador 2!")

for i in range(len(forca)):
    letras_acertadas.append("_")

while erros < 6 and acertos < len(forca):
    if erros == 0:
        print('  ____  ') 	
        print(' |    | ')
        print(' |      ')
        print(' |      ')
        print(' |      ')
    elif erros == 1:
        print('  ____  ') 	
        print(' |    | ')
        print(' |    O  ')
        print(' |      ')
        print(' |      ')
    elif erros == 2:
        print('  ____  ') 	
        print(' |    | ')
        print(' |    O  ')
        print(' |    |  ')
        print(' |      ')
    elif erros == 3:
        print('  ____  ') 	
        print(' |    | ')
        print(' |    O  ')
        print(' |    |  ')
        print(' |   /  ')
    elif erros == 4:
        print('  ____  ') 	
        print(' |    | ')
        print(' |    O  ')
        print(' |    |  ')
        print(' |   / \ ')
    elif erros == 5:
        print('  ____  ') 	
        print(' |    | ')
        print(' |    O  ')
        print(' |   /|  ')
        print(' |   / \ \n')
    
    print("      ")
    for i in range(len(forca)):
        print(letras_acertadas[i])
    tentativas  += 1

    letras_encontradas = input("\nInforme uma letra: ").upper()
    
    
    