import csv

#Cadastro dos pacientes
def perguntar(pergunta):
    resposta = input(pergunta)

    while resposta.strip() == "":
        print("Essa informação é obrigatória!")
        resposta = input(pergunta)
    return resposta


def cadastrar_paciente():
    perguntitas = {[nome:] "Nome completo: ",
        [idade:] "Idade: ",
        [telefone:] "Telefone: ",
        [endereco:] "Endereço: ",
        [alergia:] "Alergias:  ",
        [doenca:] "Doenças diagnosticadas: "}
        

    paciente = {}

    for informacao in perguntitas:
        resposta = perguntar(perguntitas[informacao])
        paciente[informacao] = resposta

    print(paciente)

cadastrar_paciente()

#SALVANDO EM CSV
"""with open("pacientes.csv", "w", newline="") as arq:
    dados = csv.writer(arq)
    for informacao in paciente:
        informacao.writerow(resposta)"""
