# ----------------- LANCHONETE ------------------

# hambur = 18
# refri = 7
# batata = 12

# qtdH = int(input("Quantos hambúrgueres você comeu?: "))
# qtdR = int(input("Quantos refrigerantes você tomou?: "))
# qtdB = int(input("Quantas batatas fritas você comeu?: "))

# valorH = hambur * qtdH
# valorR = refri * qtdR
# valorB = batata * qtdB

# valorT = valorH + valorR + valorB

# print(f"O valor total ficou R${valorT},00.")

# pagamento = int(input("Com quantos reais você quer pagar?: "))

# troco = pagamento - valorT
# print(f"Muito obrigado! aqui está seu troco: R${troco},00.")

#--------------------------- CALCULADORA ------------------------

# valor1 = int(input("Digite o primeiro VALOR: "))
# valor2 = int(input("Digite o segundo VALOR: "))

# def somar():
#     soma = valor1 + valor2
#     print(f"Soma: {soma}")

# def multiplicar():
#     mult = valor1 * valor2
#     print(f"Multiplicação: {mult}")

# def dividir():
#     div = valor1 / valor2
#     print(f"Divisão: {div}")

# def subtrair():
#     sub = valor1 - valor2
#     print(f"Subtração: {sub}")

# somar()
# subtrair()
# dividir()
# multiplicar()
# subtrair()

# -------------------------- ALUNOS NOTAS -------------------------------

# alunos = []

# for i in range(3):
#     nome = input("QUAL O SEU NOME?: ")
#     nota1 = float(input("NOTA 1ª TRIMESTRE: "))
#     nota2 = float(input("NOTA 2ª TRIMESTRE: "))
#     nota3 = float(input("NOTA 3ª TRIMESTRE: "))

#     notaMedia = round((nota1 + nota2 + nota3) / 3 , 2)
#     if notaMedia >= 6:
#         resultado = "APROVADO"
#     else:
#         resultado = "REPROVADO"

#     aluno = {
#         "nome" : nome,
#         "nota" : notaMedia,
#         "r/a?" : resultado
#     }

#     alunos.append(aluno)

# print(alunos)

# --------------------------------- NUMERO MÁGICO - JOGO --------------------------

# import random

# while True:
#     numero = random.randint(1,100)
#     nEscolhido = int(input("Olá! seja bem-vindo ao Número Mágico \nTente advinhar o número (Dica: está entre 0 a 100): "))

#     while numero != nEscolhido:
#         if numero < nEscolhido:
#             print("Muito Alto!")
#         else:
#             print("Muito Baixo!")

#         nEscolhido = int(input("Tente novamente: "))

#     print(("ACERTOOOOOOUUUUUUUUUUUU!!!"))

#     jogaNovamente = (input("Deseja jogar novamente? (s/n): "))

#     if jogaNovamente == "n":
#         print("Fim do Jogo! Muito obrigado por jogar!")
#         break
    
# ------------------------------------------ TESTES -------------------------------------------- 

# -------------------------------------- CRONOMETRO -----------------------------------------

# from time import sleep

# for i in range(1,1000):
#     print(i)
#     sleep(1)

# ---------------------------------------- RESULTADO DAS NOTAS ESCOLA --------------------------------

from time import sleep

alunos = []
alunosC = int(input("Quantos alunos você quer cadastrar?: "))

for aluno in range(alunosC):
    nome = input("Nome: ").upper()
    nota1 = int(input("Nota no primeiro trimestre: "))
    nota2 = int(input("Nota no segundo trimestre: "))
    nota3 = int(input("Nota no terceiro trimestre: "))

    notaM = ( nota1+nota2+nota3 ) / 3
    notaM = round(notaM, 2)

    resultado = "APROVADO!!!" if notaM > 7 else "REPROVADO!!!" 

    aluno = {
        "nome" : nome,
        "nota" : notaM,
        "resultado" : resultado
    }
    
    print("--------------------------------------------------------")
    print("")
    print("carregando...")
    print("")
    print("--------------------------------------------------------")
    sleep(3)

    alunos.append(aluno)
    print("\n",alunos, "\n")

