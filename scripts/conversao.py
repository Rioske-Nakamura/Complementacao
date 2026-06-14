conversoes = []
id = 1

def converter(valor, origem):
    global id
    #verifica se vai dar algum erro 
    try:

        #se a entrada for decimal transoforma em bi  e hex
        if origem == "decimal":
            decimal = int(valor)
            binario = bin(decimal)[2:]
            hexadecimal = hex(decimal)[2:].upper()

        #se se a entrada for binario transgorma em hexadicimal e decimal 
        elif origem == "binario":
            decimal = int(valor, 2)
            binario = valor
            hexadecimal = hex(decimal)[2:].upper()

        #se a entrada for hexadecimal transofrma em decimal e binario 
        elif origem == "hexadecimal":
            decimal = int(valor, 16)
            binario = bin(decimal)[2:]
            hexadecimal = valor.upper()

        else:
            return {
                "erro": "Base inválida."
            }
        #manda para o array    
        conversoes.append({
            "id": id,
            "decimal": decimal,
            "binario": binario,
            "hexadecimal": hexadecimal
        })
        #ajusta o id 
        id += 1
        #retorna o array
        return conversoes[::-1]
    #se der erro devolve uma mensagem de erro padrão 
    except:
        return {
            "erro": "Valor inválido para a base escolhida."
        }


def verificaConv():
    #retorna o array
    return conversoes[::-1]