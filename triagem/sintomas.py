from lib import perguntar,validar_resposta 

#Sintomas do paciente:
def registrar_sintomas():

    print("---REGISTRO DE SINTOMAS DO PACIENTE---")

    #Dicionário dos sintomas:

    sintomas = {
        "dor": "",
        "local_dor": "",
        "intensidade": "",
        "febre": "",
        "grau_febre": "",
        "falta_ar": "",
        "tontura": "",
        "nauseas": "",
        "sangramento": "",
        "dor_peito": "",
        "desmaio": "",
        "tempo": ""
    }

    sintomas["dor"] = validar_resposta("Está sentindo dor? (sim/nao): ")

    if sintomas["dor"] in ["sim", "s"]:
        sintomas["local_dor"] = perguntar("Onde está sentindo dor? ")
        sintomas["intensidade"] = perguntar("Intensidade da dor (leve, moderada ou intensa): ").lower()

        while sintomas["intensidade"] not in ["leve", "moderada", "intensa"]:
            print("Intensida inválida!")
            sintomas["intensidade"] = perguntar("Intensidade da dor (leve, moderada ou intensa): ").lower()

    else:
        sintomas["local_dor"] = "Não informado"
        sintomas["intensidade"] = "Não possui dor"

    sintomas["febre"] = validar_resposta("Está com febre? (sim/nao): ")

    if sintomas["febre"] in ["sim", "s"]:
        sintomas["grau_febre"] = float(input("Qual a temperatura da febre? (°c): "))
    else:
        sintomas["grau_febre"] = "Não possui febre"
        
    sintomas["falta_ar"] = validar_resposta("Está sentindo falta de ar? (sim/nao): ")
    
    sintomas["tontura"] = validar_resposta("Está sentindo tontura? (sim/nao): ")
    
    sintomas["nauseas"] = validar_resposta("Está sentindo náuseas ou vomitando? (sim/nao): ")
    
    sintomas["sangramento"] = validar_resposta("Está apresentando sangramento? (sim/nao): ")
    
    sintomas["dor_peito"] = validar_resposta("Está sentindo dor no peito? (sim/nao): ")
    
    sintomas["desmaio"] = validar_resposta("Teve algum desmaio? (sim/nao): ")
    
    sintomas["tempo"] = perguntar("Há quanto tempo está sentindo esses sintomas? ").lower()

    print("---SINTOMAS REGISTRADO!---")

    for nome, resposta in sintomas.items():
        print(nome, ":", resposta)

    return sintomas