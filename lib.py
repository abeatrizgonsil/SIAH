# Faz perguntas e impede respostas vazias

def perguntar(pergunta):

    resposta = input(pergunta)

    while resposta.strip() == "":
        print("Essa informação é obrigatória!")
        resposta = input(pergunta)

    return resposta


# Valida respostas de sim ou não
def validar_resposta(pergunta):

    resposta = perguntar(pergunta).lower()

    while resposta not in ["sim", "s", "não", "nao", "n"]:
        print("Resposta inválida! Responda sim ou não.")
        resposta = perguntar(pergunta).lower()

    return resposta