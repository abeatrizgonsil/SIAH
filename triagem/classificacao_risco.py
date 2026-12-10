#Classificação do paciente:

def classificar_risco():

    print("---CLASSIFICAÇÃO DE RISCO---")

    #Dicionário da classificação:
    classificacao = {
        "cor": "",
        "encaminhamento": ""
    }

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
        classificacao["cor"] = "VERMELHO"
        classificacao["encaminhamento"] = "Avaliação médica imediata"

    elif opcao == "2":
        classificacao["cor"] = "LARANJA"
        classificacao["encaminhamento"] = "Avaliação médica prioritária"

    elif opcao == "3":
        classificacao["cor"] = "AMARELO"
        classificacao["encaminhamento"] = "Enfermaria ou sala de observação"

    elif opcao == "4":
        classificacao["cor"] = "VERDE"
        classificacao["encaminhamento"] = "Consultório médico"

    else:
        classificacao["cor"] = "PRETO"
        classificacao["encaminhamento"]= "Sala de emergência"

    print("---CLASSIFICAÇÃO REGISTRADA---")
    print("Cor:",classificacao["cor"])
    print("Encaminhamento:", classificacao["encaminhamento"])

    return classificacao



