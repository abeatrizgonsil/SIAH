import csv

from cadastro.cadastro import cadastrar_paciente, puxar_dados_paciente
from consultas.buscar_paciente import excluir_paciente

from triagem.sintomas import registrar_sintomas
from triagem.classificacao_risco import classificar_risco
from.atendimento.encaminhamento import encaminhar_paciente
from gestao.vagas import consultar_vagas


campos = ["nome", "idade", "endereco", "contato",
          "alergias", "patologia diagnosticada"]

campos = ["nome", "idade", "sintomas", "cor", "procedimento", "local", "situacao", "observacao", "status"]


while True:
    print("\n===== SISTEMA SIAH =====")
    print("1 - Cadastrar paciente")
    print("2 - Consultar dados dos pacientes")
    print("3 - Consultar fichas dos pacientes")
    print("4 - Excluir ficha duplicada")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        paciente = cadastrar_paciente()

        with open("dados/pacientes.csv", "a", newline="", encoding="utf-8") as arq:
            escritor = csv.DictWriter(arq, fieldnames=campos)

            if arq.tell() == 0:
                escritor.writeheader()

            escritor.writerow(paciente)

        print("Paciente cadastrado com sucesso!")

        sintomas = registrar_sintomas()

        classificacao = classificar_risco()

    elif opcao == "2":
        puxar_dados_paciente()

    elif opcao == "3":
        puxar_dados_paciente()

    elif opcao == "4":
        excluir_paciente()

    elif opcao == "5":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida!")