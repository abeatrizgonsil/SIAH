import vagas

capacidade = vagas.setores.copy()

def atualizar_lotacao(setor):
    if setor in vagas.setores:

        if vagas.setores[setor] > 0:
            vagas.setores[setor] = vagas.setores - 1
            ocupados = capacidade[setor] = vagas.setores[setor]

            print("\n---LOTAÇÃO DO SETOR---")
            print("Setor:",setor)
            print("Total de vagas:",capacidade[setor])
            print("Vgas disponíveis:",vagas.setores[setor])
            print("Vagas ocupadas:" ,ocupados)

        else:
            print("\m---SETOR LOTADO---")
            print("Não existem vagas disponíveis!")
            print("Paciente precisa de avaliação para transferência.")
            print("Encaminhar para outro hospital!")