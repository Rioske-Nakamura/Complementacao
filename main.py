#importações
from flask import Flask, render_template
from flask import request

from scripts.custo_producao import custo, verificaC
from scripts.financiamento import financiamento,verificaF 
from scripts.blend_fertilizante import blend, verificaB
from scripts.matriz_talhoes import calcular_matriz, verificaM
from scripts.conversao import converter, verificaConv

#iniciando o servidor
app = Flask(__name__)

#rota da pagina incial home 
@app.route("/")
def home():
    return render_template("index.html")

#rota do financiamento
@app.route("/financiamento", methods=["GET", "POST"])
def financiamento_page():
    
    #verifca se exite ja alguma dados
    resultado = verificaF()
    if not resultado:
        resultado = None
   
        
    #puxa os dados quando tem algum post  na rota financiamento
    if request.method == "POST":
        resultado = financiamento(
            float(request.form["valor"]),
            float(request.form["juros"]),
            int(request.form["parcelas"])
        )

    #faz aparecer o html e envia os dados para o frontend 
    return render_template(
        "financiamento.html",
        resultado=resultado
    )

#rota do blend 
@app.route("/blend", methods=["GET", "POST"])
def blend_page():
    #verifca se exite ja alguma dados
    resultado = verificaB()
    if not resultado:
        resultado = None

    #puxa os dados quando tem algum post  no blend
    if request.method == "POST":
        resultado = blend(
            float(request.form["n"]),
            float(request.form["p"]),
            float(request.form["k"])
        )
    #faz aparecer o html e envia os dados para o frontend 
    return render_template(
        "blend.html",
        resultado=resultado
    )


#rota do custo
@app.route("/custo", methods=["GET", "POST"])
def custo_page():
    #verifca se exite ja alguma dados
    resultado = verificaC()
    if not resultado:
        resultado = None
    
#puxa os dados quando tem algum post  na rota
    if request.method == "POST":
        resultado = custo(
            float(request.form["cf"]),
            float(request.form["cv"]),
            float(request.form["pv"]),
            float(request.form["sacas"])
        )
    #faz aparecer o html e envia os dados para o frontend 
    return render_template(
        "custo_producao.html",
        resultado=resultado
    )



@app.route("/matrizes", methods=["GET", "POST"])
def matrizes():
    #verifca se exite ja alguma dados
    resultado = verificaM()

    if not resultado:
        resultado = None

    #puxa os dados quando tem algum post  na rota
    if request.method == "POST":
        resultado = calcular_matriz(
            float(request.form["a"]),
            float(request.form["b"]),
            float(request.form["c"]),
            float(request.form["d"]),
            float(request.form["e"]),
            float(request.form["f"]),
            float(request.form["g"]),
            float(request.form["h"]),
            float(request.form["i"]),
            float(request.form["j"]),
            float(request.form["k"]),
            float(request.form["l"])
        )
    #faz aparecer o html e envia os dados para o frontend 
    return render_template(
        "matrizes.html",
        resultado=resultado
    )

@app.route("/conversao", methods=["GET", "POST"])
def conversao():

    #verifca se exite ja alguma dados
    resultado = verificaConv()

    if not resultado:
        resultado = None

#puxa os dados quando tem algum post  na rota
    if request.method == "POST":

        resultado = converter(
            request.form["valor"],
            request.form["origem"]
        )
    #faz aparecer o html e envia os dados para o frontend 
    return render_template(
        "conversao.html",
        resultado=resultado
    )

#define a rota e 
if __name__ == "__main__":
    app.run(debug=True,host='0.0.0.0', port=5000)