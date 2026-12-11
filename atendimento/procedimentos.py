procedimentos_disponiveis = {
    "1": "Curativo",
    "2": "Administração de medicação",
    "3": "Coleta de exames",
    "4": "Sutura",
    "5": "Imobilização",
    "6": "Nebulização",
    "7": "Outro"
}

def registrar_procedimentos():
    #Permite registrar um ou mais procedimentos e devolve texto para o CSV.

    print("\n==== REGISTRO DE PROCEDIMENTOS =====")
    registros = []

    while True:
        print("\nProcedimentos disponiveis:")

        for codigo, nome in procedimentos_disponiveis.items():
            print(codigo, "-", nome)

        print("0 - Finalizar rigistro")

        opcao = input("\nEscolha um procedimento: ").strip()

        if opcao == "0":
            break

        if opcao not in procedimentos_disponiveis:
            print("Opção inválida.")
            continue

        #Identificação do procedimento

        nome = procedimentos_disponiveis[opcao]

        if opcao == "7":
            nome = input("Informe o procedimento: ").strip()

            if nome == "":
                print("O nome do procedimento é obrigatório!")
                continue

        #Situação do procedimento 

        print("\nSituação do procedimento:")
        print("1 - Solicitado")
        print("2 - Realizado")
        print("3 - Pendente")

        situacao_opcao = input("Situação: ").strip()

        while situacao_opcao not in ["1", "2", "3"]:
            print("Opção inválida!")
            situacao_opcao = input("Situação: ").strip()

        situacoes = {
            "1": "Solicitado",
            "2": "Realizado",
            "3": "Pendente"
            }

        #Observações

        observacao = input("Observações: ")

        registros.append(nome + " [" + situacoes[situacao_opcao] + "] -" + observacao)

        print("\nProcedimento registrado!")

        if len(registros) == 0:
            print("Nenhum procedimento foi registrado.")
            return ""

        print("\nProcedimentos registrados:")
        for registro in registros:
            print("-", registro)