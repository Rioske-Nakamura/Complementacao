import numpy as np

blends = []
id = 1

def blend(n, p, k):
    global id

    try:
        A = np.array([
            [0.45, 0.10, 0.05],
            [0.00, 0.46, 0.00],
            [0.00, 0.00, 0.60]
        ])

        b = np.array([n, p, k])

        det = np.linalg.det(A)

        if abs(det) < 1e-10:
            return {
                "erro": "Sistema sem solução única."
            }

        x = np.linalg.solve(A, b)

        blends.append({
            "id": id,
            "determinante": round(det, 4),
            "ureia": round(x[0], 2),
            "superfosfato": round(x[1], 2),
            "kcl": round(x[2], 2)
        })

        id += 1

        return blends[::-1]
    except:
        return {
            "erro": "Valor inválido para a base escolhida."
        }


def verificaB():
    return blends[::-1]