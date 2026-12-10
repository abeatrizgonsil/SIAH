#Classificação do paciente:

def classificar_risco():

    print("---CLASSIFICAÇÃO DE RISCO---")

    print("1-VERMELHO")
    print("2-LARANJA")
    print("3-AMARELO")
    print("4-VERDE")
    print("5-PRETO")

    opcao = input("Classificação: ")


    while opcao not in ["1", "2", "3", "4", "5"]:
        print("Opção inválida! Tente novamente.")
        opcao = input("Classificação: ")

    if opcao == "1":
        classificacao = "VERMELHO"
        encaminhamento = "Avaliação médica imediata"

    elif opcao == "2":
        classificacao = "LARANJA"
        encaminhamento = "Avaliação médica prioritária"

    elif opcao == "3":
        classificacao = "AMARELO"
        encaminhamento = "Enfermaria ou sala de observação"

    elif opcao == "4":
        classificacao = "VERDE"
        encaminhamento = "Consultório médico"

    else:
        classificacao = "PRETO"
        encaminhamento = "Sala de emergência"

    print("---CLASSIFICAÇÃO REGISTRADA---")
    print("Cor:",classificacao)
    print("Encaminhamento:", encaminhamento)

    return classificacao,encaminhamento



