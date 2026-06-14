import numpy as np

matrizes = []
id = 1

def calcular_matriz(
    a, b, c, d,
    e, f, g, h,
    i, j, k, l
):
    try:
        global id

        talhoes = np.array([
            [a, b, c, d],
            [e, f, g, h],
            [i, j, k, l]
        ])

        matrizes.append({
            "id": id,
            "matriz": talhoes.tolist(),
            "media_geral": round(talhoes.mean(), 2),
            "melhor_setor": int(talhoes.max()),
            "media_linha": talhoes.mean(axis=1).round(2).tolist(),
            "total_estimado": round(
                talhoes.sum() * 300 / talhoes.size,
                2
            )
        })

        id += 1

        return matrizes[::-1]
    except:
        return {
            "erro": "Valor inválido para a base escolhida."
        }


def verificaM():
    return matrizes[::-1]