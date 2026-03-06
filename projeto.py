import random
print("Escolha sua dificuldade:")
print("1 - Fácil ")
print("2 - Médio ")
print("3 - Difícil")

opcao = input("Digite o nível (1, 2 ou 3): ")
if opcao == "1":
    sorteio_max = 5
    tentativas_max = 3
elif opcao == "2":
    sorteio_max = 10
    tentativas_max = 3
else:
    sorteio_max = 100
    tentativas_max = 10

numero = random.randint(0, sorteio_max)
tentativas = 1
while (tentativas <= tentativas_max):
    print(f"tentativa {tentativas} de {tentativas_max}")
    chute = int(input(f"Digite o seu chute (0 a {sorteio_max}): "))

    if chute == numero:
        print("Parabéns, você é o bonzão memo")
        break
    else:
        if chute < numero:
            print("Errou! O número secreto é MAIOR que o seu chute.")
        else:
            print("Errou! O número secreto é MENOR que o seu chute.")
           
    tentativas = tentativas + 1
print("O número sorteado era:")
print(numero)
print("### FIM DO JOGO BETA ###")