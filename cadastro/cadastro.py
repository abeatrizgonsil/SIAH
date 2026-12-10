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
    alergia = str(perguntar("O paciente tem alergia? ")).lower
    if alergia == "sim" or "s":
        alergia = str(perguntar("Digite a alergia: "))
        paciente["alergia"] = alergia
        outra = str(perguntar("Tem outra alergia?")).lower
        while outra == "sim" or "s":
            alergia = str(perguntar("Digite a alergia: "))
            paciente["alergia"] = alergia
            doenca = str(perguntar("Tem doença diagnósticada? "))
            if doenca == "sim" or "s":
             str(perguntar("Digite a doença diagnósticada: "))
             paciente["alergia"] = alergia
            outra_doença = str(perguntar("Tem outra? ")).lower
            while outra_doença == "sim" or "s":
                str(perguntar("Digite a doença: "))
    
    


    
    #continuar com os inputs
paciente = {
        "nome": nome,
        "idade": idade,
        "endereco": endereco,
        "contato": contato,
        
    }

    
print(paciente)
   # return paciente

cadastrar_paciente()

#SALVANDO EM CSV
"""with open("pacientes.csv", "w", newline="") as arq:
    dados = csv.writer(arq)
    for informacao in paciente:
        informacao.writerow(resposta)"""

