def verificar_vagas(setor):
    vagas = 0
    for leito in leitos:

        if leito ["setor"] == setor:
           
            if leito ["status"] == "disponível":
                vagas = vagas + 1
                
    print("\n---CONSULTA DE VAGAS---")
    print("Setor: ", setor)
    print("Vagas disponíveis: ",vagas)