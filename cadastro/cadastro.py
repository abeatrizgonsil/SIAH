import csv

#Cadastro dos pacientes
def perguntar(pergunta):
    resposta = input(pergunta)

    while resposta.strip() == "":
        print("Essa informação é obrigatória!")
        resposta = input(pergunta)
    return resposta


def cadastrar_paciente():
             
    nome = perguntar("Nome: ")
    idade = int(perguntar("Idade: "))
    endereco = perguntar("Endereço: ")   #Perguntas basicas
    contato = int(perguntar("Contato: "))
    alergia = str(perguntar("O paciente tem alergia? ")).lower()
    alergias = []
    while alergia == "sim" or  alergia == "s":
        alergia = str(perguntar("Digite a alergia: "))
        alergias.append(alergia)
        alergia = input("Tem outra alergia? ")
    paciente["alergias"] = alergias

    doenca = str(perguntar("Tem doença diagnósticada? "))
    if doenca == "sim" or doenca == "s":
             str(perguntar("Digite a doença diagnósticada: "))
             paciente["doenca"] = doenca
             outra_doença = str(perguntar("Tem outra? ")).lower()

        while outra_doença == "sim" or outra_doença == "s":
                str(perguntar("Digite a doença: "))

                paciente = {
                            "nome": nome,
                            "idade": idade,
                            "endereco": endereco,
                            "contato": contato,}
    
    
    return paciente
paciente = cadastrar_paciente()
print(paciente)

#SALVANDO EM CSV
"""with open("pacientes.csv", "w", newline="") as arq:
    dados = csv.writer(arq)
    for informacao in paciente:
        informacao.writerow(resposta)"""

