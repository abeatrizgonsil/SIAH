# Dicionário de relação entre classificação de risco e os setores

encaminhamentos = {
    "vermelho": {
        "setor": "Sala de Reanimação",
        "orientacao": "Atendimento imediato."
    },
    "laranja": {
        "setor": "Sala de emergência",
        "orientacao": "Atendimento médico prioritário."
    },
    "amarelo": {
        "setor": "Sala de observação Adulta",
        "orientacao": "Atendimento e acompanhamento."
    },
    "verde": {
        "setor": "Consultório",
        "orientacao": "Atendimento ambulatorial."
    },
    "preto": {
        "setor": "Setor de emergências especificas",
        "orientacao": "Encaminhamento conforme avaliação da equipe."
    }
}


def encaminhar_paciente(classificacao, sintomas=None):

    print("\n===== ENCAMINHAMENTO DO PACIENTE =====")

    # Padronizando a classificação
    cor = str(classificacao).strip().lower()

    # Verificando se a classificação existe
    if cor not in encaminhamentos:
        print("Classificação não reconhecida!")

        return None

    # Obtendo informações do encaminhamento
    dados = encaminhamentos[cor]

    encaminhamento = {
        "classificacao": cor,
        "setor": dados["setor"],
        "orientacao": dados["orientacao"],
        "sintomas": sintomas if sintomas is not None else {}
    }

    # Exibindo informações
    print("Classificação:", encaminhamento["classificacao"])
    print("Setor de destino:", encaminhamento["setor"])
    print("Orientação:", encaminhamento["orientacao"])

    print("======================================")

    return encaminhamento