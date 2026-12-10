#Sintomas do paciente:

def registrar_sintomas():

    print("---REGISTRO DE SINTOMAS DO PACIENTE---")

    sintomas = {}

    sintomas["dor"] = input("Está sentindo dor? (sim/nao): ").lower()

    if sintomas["dor"] == "sim":
        sintomas["local_dor"] = input("Onde está sentindo dor? ")
        sintomas["intensidade"] = input("Intensidade da dor (leve, moderada ou intensa): ")
    else:
        sintomas["local_dor"] = "Não informado"
        sintomas["intensidade"] = "Não possui dor"

    sintomas["febre"] = input("Está com febre? (sim/nao): ").lower()

    if sintomas["febre"] == "sim":
        sintomas["grau_febre"] == input("Qual a temperatura da febre? (°c): ")
    else:
        sintomas["grau_febre"] = "Não possui febre"
        
    sintomas["falta_ar"] = input("Está sentindo falta de ar? (sim/nao): ").lower()
    
    sintomas["tontura"] = input("Está sentindo tontura? (sim/nao): ").lower()
    
    sintomas["nauseas"] = input("Está sentindo náuseas ou vomitando? (sim/nao): ").lower()
    
    sintomas["sangramento"] = input("Está apresentando sangramento? (sim/nao): ").lower()
    
    sintomas["dor_peito"] = input("Está sentindo dor no peito? (sim/nao): ").lower()
    
    sintomas["desmaio"] = input("Teve algum desmaio? (sim/nao): ").lower()
    
    sintomas["tempo"] = input("Há quanto tempo está sentindo esses sintomas? ")


    print("---SINTOMAS REGISTRADO!---")

    for nome, resposta in sintomas.items():
        print(nome, ":", resposta)

    return sintomas

#puxar o dicionario de bia para pegar os dados e colocar os sintomas na ficha com ps dados


#colocar no dicionario de bia para collocar os sintomas

#paciente = {"nome": nome,"sintomas":sintomas, "classificacao":classificacao}

#pacientes = [paciente,......]