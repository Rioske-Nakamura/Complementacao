financiamentos = []
id = 1
def financiamento(valor, taxa, parcelas):
    global id

    try:
        taxa = taxa / 100

        pmt = valor * (
            taxa * (1 + taxa) ** parcelas
        ) / (
            (1 + taxa) ** parcelas - 1
        )
        financiamentos.append({
            "id": id,
            "valor": valor,
            "taxa": taxa,
            "parcelas": parcelas,
            "parcela": round(pmt, 2),
            "total_pago": round(pmt * parcelas, 2)
        })
        id = id + 1

        return financiamentos[::-1]
    except:
        return {
            "erro": "Valor inválido para a base escolhida."
        }


def verificaF():
    return financiamentos[::-1]