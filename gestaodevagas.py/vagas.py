#Dicionário com os setores

setores = {
#VERMELHO
    "Sala de Reanimação": 5,
    "Sala de Estabilização": 3,
    "UTI de adulto": 4,
    "UTI Infantil": 2 
#LARANJA
    "Sala de emergência": 10,
    "Sala de traumas": 8,
    "Sala de procedimentos": 8,
#AMARELO
    "Sala de observação Adulta": 5,
    "Sala de observação Infantil": 3,
    "Internação": 5,
#VERDE
    "Consultório": 2,
    "Consultório Infantil": 1,
    "Sala para curativos": 1,
#PRETO
    "Setor de emergências especificas": 1
}

def verificar_vagas(setor):
    if setor in setores:
        if setores[setor] > 0:
            print("Existe vaga disponível!")
            print("Vagas restantes:" ,setores [setor])
        else:
            print("Não existe vaga disponível!")
        else:
            print("Setor não encontrado!")

    print("\n---CONSULTA DE VAGAS---")
    print("Setor: ", setor)
    print("Vagas disponíveis: ",vagas)