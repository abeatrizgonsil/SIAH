import csv

#Cadastro dos pacientes
def perguntar(pergunta):
    resposta = input(pergunta)

    while resposta.strip() == "":
        print("Essa informação é obrigatória!")
        resposta = input(pergunta)
    return resposta


def cadastrar_paciente():
    nome = str(input("Nome: "))
    idade = int(input("Idade: "))
    endereco = input("Endereço: ")   #Perguntas basicas
    contato = int(input("Contato: "))
    alergia = str(input("O paciente tem alergia? ")).lower
    if alergia == "sim" or "s":
        alergia = str(input("Digite a alergia: "))
        paciente["alergia"] = "alergia"
        outra = str(input("Tem outra alergia?")).lower
        while outra == "sim" or "s":
            alergia = str(input("Digite a alergia: "))
            paciente["alergia"] = "alergia"
            doenca = str(input("Tem doença diagnósticada? "))
            if doenca == "sim" or "s":
             str(input("Digite a doença diagnósticada: "))
            outra_doença = str(input("Tem outra? ")).lower
            while outra_doença == "sim" or "s":
                str(input("Digite a doença: "))
    
    


    
    #continuar com os inputs
paciente = {
        "nome": nome,
        "idade":idade,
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
