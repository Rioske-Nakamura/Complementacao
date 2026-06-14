custos=  []
id= 1
def custo(custo_fixo, custo_variavel, preco_venda, sacas):
    global id
    try:
        custo_total = custo_fixo + custo_variavel * sacas

        ponto_equilibrio = (
            custo_fixo /
            (preco_venda - custo_variavel)
        )
        custos.append({
        "id": id,
            "custo_total": round(custo_total, 2),
            "ponto_equilibrio": round(ponto_equilibrio, 2),
            "custo_fixo": custo_fixo, 
            "custo_variavel": custo_variavel, 
            "preco_venda": preco_venda, 
            "sacas": sacas,})
        id+=1
        return  custos[::-1]
    except:
        return {
            "erro": "Valor inválido para a base escolhida."
        }


def verificaC():
    return custos[::-1]