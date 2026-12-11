#Dicionário com os setores

setores = {
#VERMELHO
    "Sala de Reanimacao": 5,
    "Sala de Estabilizacao": 3,
    "UTI": 6,
#LARANJA
    "Sala de emergencia": 10,
    "Sala de traumas": 8,
    "Sala de procedimentos": 8,
#AMARELO
    "Sala de observacao": 8,
    "Internacao": 5,
#VERDE
    "Consultório": 3,
    "Sala para curativos": 1,
#PRETO
    "Setor de emergências especificas": 1
}

# Guarda a quantidade inicial de vagas
capacidade = setores.copy()


# Funcao para verificar vagas e atualizar a lotacao
def consultar_vagas(setor):

    # Verifica se o setor existe e possui vagas
    if setor in setores and setores[setor] > 0:

        # Mostra que existe vaga disponivel
        print("Existe vaga disponivel!")

        # Diminui uma vaga quando o paciente ocupa o setor
        setores[setor] = setores[setor] - 1

        # Calcula a quantidade de vagas ocupadas
        ocupados = capacidade[setor] - setores[setor]

        # Mostra as informacoes da lotacao
        print("\n--- LOTACAO DO SETOR ---")
        print("Setor:", setor)
        print("Total de vagas:", capacidade[setor])
        print("Vagas disponiveis:", setores[setor])
        print("Vagas ocupadas:", ocupados)

    else:

        # Informa que nao existe vaga ou setor
        print("Setor lotado ou nao encontrado!")
        print("Verificar disponibilidade para transferencia.")