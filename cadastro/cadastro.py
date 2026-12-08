#Cadastro dos pacientes
"""def cadastrar_paciente():
    print("--------------------")
    print("CADASTRO DO PACIENTE")
    print("--------------------")
    nome = str(input("Nome Completo: "))
    idade = int(input("Idade: "))
    telefone = int(input("Telefone: "))
    endereco = input("Endereço: ")
    alergia = str(input("Alergias:  "))
    doenca = str(input("Doenças diagnosticadas: "))"""

perguntas = [
    "Nome Completo: ",
    "Idade: ",
    "Telefone: ",
    "Endereço: ",
    "Alergias: ",
    "Doenças diagnosticadas: "
]
for i in range(len(perguntas)):
    resposta = input(perguntas[i])
    resposta.append(resposta)
  