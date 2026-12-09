def encaminhar_paciente(classificacao, sintomas=None):
    print("\n--- ENCAMINHAMENTO DO PACIENTE ---")

    cor = classificacao.strip().lower()

    if cor == "PRETO":
        setor = "Sala de emergência"
        orientacao = "Atendimento imediato de reanimação / emergência"
    elif cor == "VERMELHO":
        setor = "UTI / Sala de emergência"
        orientacao = "Atendimento médico imediato"
    elif cor == "LARANJA":
        setor = "Centro cirúrgico / Sala de procedimentos"
        orientacao = "Avaliação médica prioritária"
    elif cor == "AMARELO":
        setor = "Sala de observação / Enfermaria"
        orientacao = "Acompanhamento e reavaliação contínua"
    elif cor == "VERDE":
        setor = "Consultório médico"
        orientacao = "Atendimento ambulatorial / não urgente"
    else:
        setor = "Triagem / Recepção"
        orientacao = "Classificação não reconhecida; verificar com a equipe"

    return {
        "classificacao": cor,
        "setor": setor,
        "orientacao": orientacao
    }