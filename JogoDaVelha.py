import os

def limpar_sistema():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
        
class EscolhaInvalida(Exception):
    pass

def ValidarValor(valor):
    if valor < 0:
        raise ValueError(f"Erro: o valor não pode ser menor ou igual a zero!")
    elif valor > 2:
        raise ValueError("Erro: o valor não pode ser maior que 3.") 

def AdicionarMarca(linha, coluna, lista, vez):
    if lista[linha][coluna] == "X" or lista[linha][coluna] == "O":
        raise EscolhaInvalida("Erro: esse espaço já foi preenchido!")
    if vez % 2 == 1:
        lista[linha][coluna] = "X"
    else:
        lista[linha][coluna] = "O"

jogo_da_velha = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
vez_jogador = 1
vitoria = False
validar = False

print("BEM-VINDO JOGADORES!\n")

while vitoria == False:
    print(f" {jogo_da_velha[0][0]}  |  {jogo_da_velha[0][1]}  |  {jogo_da_velha[0][2]}")
    print(f" {jogo_da_velha[1][0]}  |  {jogo_da_velha[1][1]}  |  {jogo_da_velha[1][2]}")
    print(f" {jogo_da_velha[2][0]}  |  {jogo_da_velha[2][1]}  |  {jogo_da_velha[2][2]}")

    if vez_jogador % 2 == 1:
        validar = False
        while validar == False:
            
            print("Jogador 1:\n")

            while validar == False:
                escolha_linha = int(input("Escolha a linha que você deseja jogar: "))
                escolha_linha = escolha_linha - 1

                try:
                    ValidarValor(escolha_linha)
                    validar = True
                except ValueError as e:
                    print(f"{e}\n")
        
            validar = False
            while validar == False:
                escolha_coluna = int(input("Agora a coluna: "))
                escolha_coluna = escolha_coluna - 1

                try:
                    ValidarValor(escolha_coluna)
                    validar = True
                except ValueError as e:
                    print(f"{e}\n")

            validar = False
            try:
                AdicionarMarca(escolha_linha, escolha_coluna, jogo_da_velha, vez_jogador)
                validar = True
            except EscolhaInvalida as e:
                print(f"{e}\n")
    else:
        validar = False
        while validar == False:
            
            print("Jogador 2:\n")

            while validar == False:
                escolha_linha = int(input("Escolha a linha que você deseja jogar: "))
                escolha_linha = escolha_linha - 1

                try:
                    ValidarValor(escolha_linha)
                    validar = True
                except ValueError as e:
                    print(f"{e}\n")
        
            validar = False
            while validar == False:
                escolha_coluna = int(input("Agora a coluna: "))
                escolha_coluna = escolha_coluna - 1

                try:
                    ValidarValor(escolha_coluna)
                    validar = True
                except ValueError as e:
                    print(f"{e}\n")

            validar = False
            try:
                AdicionarMarca(escolha_linha, escolha_coluna, jogo_da_velha, vez_jogador)
                validar = True
            except EscolhaInvalida as e:
                print(f"{e}\n")
    
    vez_jogador += 1
    limpar_sistema()

    if vez_jogador > 3:
        if jogo_da_velha[escolha_linha][0] != " " and jogo_da_velha[escolha_linha][0] == jogo_da_velha[escolha_linha][1] and jogo_da_velha[escolha_linha][0] == jogo_da_velha[escolha_linha][2]:
            vitoria = True
        elif jogo_da_velha[0][escolha_coluna] != " " and jogo_da_velha[0][escolha_coluna] == jogo_da_velha[1][escolha_coluna] and jogo_da_velha[0][escolha_coluna] == jogo_da_velha[2][escolha_coluna]:
            vitoria = True
        elif jogo_da_velha[0][0] != " " and jogo_da_velha[0][0] == jogo_da_velha[1][1] and jogo_da_velha[0][0] == jogo_da_velha[2][2]:
            vitoria = True
        elif jogo_da_velha[2][0] != " " and jogo_da_velha[2][0] == jogo_da_velha[1][1] and jogo_da_velha[2][0] == jogo_da_velha[2][2]:
            vitoria = True
    
    if vez_jogador == 10 and vitoria == False:
        print("Deu velha! Tentem novamente!")
        input()
        limpar_sistema()
        vez_jogador = 1

        for i in range(0, 3):
            for j in range(0, 3):
                jogo_da_velha[i][j] = " "

vez_jogador -= 1

if vez_jogador % 2 == 1:
    print("Parabéns Jogador 1, você ganhou!")
else:
    print("Parabéns Jogador 2, você ganhou!")

input()