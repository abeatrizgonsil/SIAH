#Lista de procedimentos disponíveis para registro

procedimentos_disponiveis = {
    "1": "Curativo",
    "2": "Administração de medicação",
    "3": "Coleta de exames",
    "4": "Sutura",
    "5": "Imobilização",
    "6": "Nebulização",
    "7": "Outro"
}

def registrar_procedimentos(paciente=nome): #importar do dicionário principal

    print("\n==== REGISTRO DE PROCEDIMENTOS =====")
    procedimentos = []

    #Identificação do paciente
    if isinstance(paciente, dict):
        nome = paciente.get("nome", "Não informado")
    else:
        nome = "Não informado"
    print("Paciente: ", nome)

    while True:

        print("\n--- PROCEDIMENTOS DISPONÍVEIS ---")

        for codigo, nome_procedimentos in procedimentos_disponiveis.items():
            print(codigo, "-", nome_procedimentos)

        print("0 - Finalizar rigistro")

        opcao = input("\nEscolha um procedimento: ").strip()

        if opcao == "0":
            break

        if opcao not in procedimentos_disponiveis:
            print("Opção inválida! Tente novamente.")
            continue

        #Identificação do procedimento

        nome_procedimento = procedimentos_disponiveis[opcao]

        if opcao == "7":
            nome_procedimento = input("Informe o procedimento: ").strip()

            if nome_procedimento == "":
                print("O nome do procedimento é obrigatório!")
                continue

        #Situação do procedimento 

        print("\nSituação do procedimento:")
        print("1 - Solicitado")
        print("2 - Realizado")
        print("3 - Pendente")

        situacao = input("Escolha: ").strip()

        while situacao not in ["1", "2", "3"]:
            print("Opção inválida!")
            situacao = input("Escolha: ").strip()

        situacoes = {
            "1": "Solicitado",
            "2": "Realizado",
            "3": "Pendente"
            }

        #Observações

        observacao = input("Observações: ")

        #Registrando no dicionário

        registro = {"procedimento": nome_procedimento,
        "Situacao": situacoes[situacao],
        "observacao": observacao}

        procedimentos.append(registro)

        print("\nProcedimento registrado!")

        #Dicionário final

        dados_procedimentos = {
            "paciente": nome,
            "quantidade": len(procedimentos),
            "procedimentos": procedimentos
        }

        #Exibindo os registros

        print("\n===== PROCEDIMENTOS REGISTRADOS =====")

        if procedimentos in procedimentos:
            print("\nProcedimento:", procedimento[procedimento])
            print("\nSituação:", procedimento["situacao"])
            print("\n Observação:", procedimento[observacao])
        else:
            print("Nenhum procedimento registrado.")

        print("\nTotal", len(procedimentos))

        print("=======================================================")

        return dados_procedimentos