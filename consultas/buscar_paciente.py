import csv
def excluir_paciente():

    print("\n===== EXCLUIR FICHA DUPLICADA =====")

    contato = input("Digite o contato da ficha: ")

    pacientes = []

    with open("dados/pacientes.csv", "r", encoding="utf-8") as arq:
        dados = csv.DictReader(arq)

        for paciente in dados:
            pacientes.append(paciente)

    encontrados = []

    for paciente in pacientes:
        if paciente["contato"] == contato:
            encontrados.append(paciente)

    if len(encontrados) == 0:
        print("Nenhuma ficha encontrada!")
        return

    print("\nFichas encontradas:")

    for i in range(len(encontrados)):
        print("\nFicha", i + 1)
        print("Nome:", encontrados[i]["nome"])
        print("Contato:", encontrados[i]["contato"])
        print("Idade:", encontrados[i]["idade"])

    if len(encontrados) == 1:
        print("Só existe uma ficha com esse contato.")
        print("Não é possível confirmar que ela é duplicada.")
        return

    escolha = input("\nDigite o número da ficha duplicada: ")

    if escolha not in [str(i + 1) for i in range(len(encontrados))]:
        print("Opção inválida!")
        return

    confirmar = input("Confirma a exclusão? (sim/não): ").lower()

    if confirmar == "sim" or confirmar == "s":

        ficha = encontrados[int(escolha) - 1]

        pacientes.remove(ficha)

        with open("dados/pacientes.csv", "w", newline="", encoding="utf-8") as arq:
            campos = ["nome", "idade", "endereco", "contato",
                      "alergias", "patologia diagnosticada"]

            escritor = csv.DictWriter(arq, fieldnames=campos)
            escritor.writeheader()
            escritor.writerows(pacientes)

        print("Ficha excluída com sucesso!")

    else:
        print("Exclusão cancelada!")