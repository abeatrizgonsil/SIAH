import csv

from cadastro.cadastro import cadastrar_paciente, puxar_dados_paciente
from consultas.buscar_paciente import excluir_paciente

from triagem.sintomas import registrar_sintomas
from triagem.classificacao_risco import classificar_risco
from.atendimento.encaminhamento import definir_encaminhamento
from gestao.vagas import setores, consultar_vagas


campos = ["nome", "idade", "endereco", "contato",
          "alergias", "patologia diagnosticada"]

campos_atendimento = ["nome", "idade", "sintomas", "cor", "procedimento", "local", "situacao", "observacao", "status"]

def procurar_outro_setor(setor_atual):

    for setor in setores:
        if setor != setor_atual and setores[setor] > 0:
            return sintomas
    return None

def puxar_dados_atendimento():

    try:
        with open(
            "dados/atendimentos.csv",
            "r",
            newline="",
            encoding="utf-8"
        ) as arq:

            leitor = csv.DictReader(arq)

            print("\n===== DADOS DOS ATENDIMENTOS =====")

            encontrou = False

            for atendimento in leitor:
                encontrou = True

                print("\n------------------------------")
                print("Nome:", atendimento["nome"])
                print("Idade:", atendimento["idade"])
                print("Sintomas:", atendimento["sintomas"])
                print("Cor:", atendimento["cor"])
                print("Procedimento:", atendimento["procedimento"])
                print("Local:", atendimento["local"])
                print("Situação:", atendimento["situacao"])
                print("Observação:", atendimento["observacao"])
                print("Status:", atendimento["status"])

            if not encontrou:
                print("Nenhum atendimento registrado.")

    except FileNotFoundError:
        print("Nenhum atendimento foi registrado ainda.")

while True:
    print("\n===== SISTEMA SIAH =====")
    print("1 - Cadastrar paciente")
    print("2 - Consultar dados dos pacientes")
    print("3 - Consultar atendimentos")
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

        encaminhamento = definir_encaminhamento(classificacao["cor"])

        procedimento = encaminhamento["procedimento"]
        local = encaminhamento["setor"]
        observacao = encaminhamento["observacao"]

        tem_vaga = consultar_vagas(local)

        if tem_vaga:
            status = "Alojado"
            situacao = "Paciente alojado no setor"
            local_final = local
        else:
            outro_setor = procurar_outro_setor(local)

            if outro_setor:
                consultar_vagas(outro_setor)

                status = "Transferido"
                situacao = "Paciente transferido por falta de vaga."
                local_final = outro_setor

                observacao = (observacao + " Transferência realizada por falta de vaga.")
            else:

                status = "Transferido"
                situacao = "Não há vaga disponível."
                local_final = "Sem vaga disponível"

            print("\n----- RESULTADO DO ATENDIMENTO -----")
            print("Nome: ", paciente["nome"])
            print("Idade: ", paciente["idade"])
            print("Cor: ", classificacao["cor"])
            print("Procedimento: ", procedimento)
            print("Local: ", local_final)
            print("Situação: ", situacao)
            print("Observação: ", observacao)
            print("Status: ", status)

            registro_atendimento = {
                "nome": paciente["nome"],
                "Idade": paciente["idade"],
                "sintomas": sintomas,
                "cor": classificacao["cor"],
                "procedimento": procedimento,
                "local": local_final,
                "situacao": situacao,
                "observacao": observacao,
                "status": status
            }

            #Salva no csv de atendimentos

            with open("dados/atendimento.csv", "a", newline="", encoding="utf-8") as arq:

                escritor = csv.DictWriter(arq, fieldnames=campos_atendimento)

                if arq.tell() == 0:
                    escritor.writeheader()

                escritor.writerow(registro_atendimento)

            print("\nAtendimento registrado com sucesso!")

    elif opcao == "2":
        puxar_dados_paciente()

    elif opcao == "3":
        puxar_dados_atendimento()

    elif opcao == "4":
        excluir_paciente()

    elif opcao == "5":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida!")