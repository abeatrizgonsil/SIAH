encaminhamentos = {

    "vermelho": {
        "procedimento": "Atendimento de emergência",
        "setor": "UTI",
        "observacao": "Atendimento imediato"
    },

    "laranja": {
        "procedimento": "Avaliação médica prioritária",
        "setor": "sala-de-emergencia",
        "observacao": "Atendimento prioritário."
    },

    "amarelo": {
        "procedimento": "Observação e avaliação médica",
        "setor": "internacao",
        "observacao": "Paciente deve permanecer em acompanhamento."
    },

    "verde": {
        "procedimento": "Atendimento ambulatorial",
        "setor": "consultorio",
        "observacao": "Atendimento de menor urgência."
    },

    "preto": {
        "procedimento": "Avaliação específica",
        "setor": "setor-de-emergencias-especificas",
        "observacao": "Encaminhar conforme avaliação da equipe."
    }
}


def definir_encaminhamento(cor):

    return encaminhamentos[cor].copy()