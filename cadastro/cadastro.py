import csv
import os

#Cadastro dos pacientes
def perguntar(pergunta):
    resposta = input(pergunta)

    while resposta.strip() == "":
        print("Essa informação é obrigatória!")
        resposta = input(pergunta)
    return resposta

def validar_resposta(pergunta):
     resposta = perguntar(pergunta).lower()
     while resposta not in ["sim", "s", "não", "nao", "n"]:
          print("Resposta inválida! responda sim ou não.")
          resposta = perguntar(pergunta).lower()
     return resposta


def cadastrar_paciente():
    paciente = {}
 #Perguntas basicas
    nome = perguntar("Nome: ")
    paciente["nome"] = nome

    idade = int(perguntar("Idade: "))
    paciente["idade"] = idade

    endereco = perguntar("Endereço: ")
    paciente["endereco"]  = endereco 
    
    contato = perguntar("Contato: ")
    paciente["contato"] = contato

    tem_alergia = validar_resposta("O paciente tem alergia? ").lower()
    if tem_alergia == "sim" or tem_alergia == "s":
        alergias = []
        alergia = perguntar("Digite a alergia: ")
        alergias.append(alergia)
        while True:
            outra_alergia = validar_resposta("Tem outra alergia? ").lower()
            if outra_alergia == "sim" or outra_alergia == "s":
                alergia = perguntar("Digite a alergia: ")
                alergias.append(alergia)

            else:
                 break
        paciente["alergias"] = alergias

    else:
         paciente["alergias"] = ["Não possui/Não descoberta."]

    tem_doenca = validar_resposta("Tem doença diagnósticada? ").lower()
    if tem_doenca == "sim" or tem_doenca == "s":
            patologias = []
            patologia = str(perguntar("Digite a doença diagnósticada: "))
            patologias.append(patologia)

            while True:
                outra_patologia = validar_resposta("Tem outra? ").lower()
                if outra_patologia == "sim" or outra_patologia == "s":
                     patologia = (perguntar("Digite a doença: "))
                     patologias.append(patologia)
                else:
                     break

            paciente["patologia diagnosticada"] = patologias
    else:
         paciente["patologia diagnosticada"] = ["Não possui."]
    
    return paciente


#CSV
"""campos = ["nome", "idade", "endereco", "contato", "alergias", "patologia diagnosticada"]
with open("dados/pacientes.csv", "a", newline="") as arq:
    escritor = csv.DictWriter(arq, fieldnames=campos)
    if arq.tell() == 0:
        escritor.writeheader()
   
    escritor.writerow(paciente)"""


def puxar_dados_paciente():
    with open("dados/pacientes.csv", "r", encoding="utf-8") as arq:
         dados = csv.DictReader(arq)
         for paciente in dados:
              print(paciente)
