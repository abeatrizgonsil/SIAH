#Dicionário com os setores

setores = {
#VERMELHO
    "UTI": 12,
#LARANJA
    "sala-de-emergencia": 12,
#AMARELO
    "internacao": 15,
#VERDE
    "consultorio": 14,
#PRETO
    "setor-de-emergencias-especificas": 7
}

# Guarda a quantidade inicial de vagas
capacidade = setores.copy()


# Funcao para verificar vagas e atualizar a lotacao
def consultar_vagas(setor):

    # Verifica se o setor existe e possui vagas
    if setor in setores and setores[setor] > 0:

        print("Existe vaga disponivel!")

        setores[setor] = setores[setor] - 1

        ocupados = capacidade[setor] - setores[setor]

        print("\n--- LOTACAO DO SETOR ---")
        print("Setor:", setor)
        print("Total de vagas:", capacidade[setor])
        print("Vagas disponiveis:", setores[setor])
        print("Vagas ocupadas:", ocupados)

        return True

    else:

        print("Setor lotado ou nao encontrado!")
        print("Verificar disponibilidade para transferencia.")

        return False