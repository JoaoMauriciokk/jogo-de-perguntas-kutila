pontos = 0
#Titulo e descrição
print("Jogo de Perguntas")
print("O jogo será trabalhado na forma de utilizar dados externos, utilizando a ideia de INPUT")
print("O tema será Neon Genesis Evangelion(1995) e o Filme The End of Evangelion(1997).")
print("Digite 1 para a letra 'A', 2 para 'B', 3 para 'C'e 4 para'F'")
#perguntas
print("Primeira pergunta: Quantos Evangelions foram apresentados na serie?")
print("A)3      B)5     C)13    D)4")
resposta1 = int(input())
if resposta1 == 3:
    print("Você acertou!!!")
    pontos = pontos + 1
else:
    print("Você errou!!!")

print("Segunda pergunta: Quantos pilotos aparecem?")
print("A)3      B)4     C)2     D)5")
resposta2 = int(input())
if resposta2 == 4:
    print("Você acertou!!!")
    pontos = pontos + 1
else:
    print("Você errou!!!")

print("Terceira pergunta: Quantos Anjos aparecem?")
print("A)17     B)15    C)14    D)16")
resposta3 = int(input())
if resposta3 == 1:
    print("Você acertou!!!")
    pontos = pontos + 1
else:
    print("Você errou!!!")

print("Quarta pergunta: O que acontece nos episodios 25 e 2?")
print("A)Segundo impacto    B)Terceiro impacto  C)Alguma coisa  D)Nenhuma das alternatiavas")
resposta4 = int(input())
if resposta4 == 2:
     print("Você acertou!!!")
     pontos = pontos + 1
else:
    print("Você errou!!!")

print("Pergunta Final: Qual é o melhor piloto?")
print("A)Shinji Ikari   B)Rei Ayanami   C)Asuka Langley Soryu   D)Kaworu Nagisa")
resposta5 = int(input())
if resposta5 == 2:
     print("Você acertou!!!")
     pontos = pontos + 1
else:
    print("Você errou!!!")
#Resultados
if(pontos >=3):
    if(pontos == 5):
        print("Você acertou tudo Parabens!!!")
    else:
        print("Você ganhou!!!")
else:
    print("Você nao ganhou tente novamente💔")
