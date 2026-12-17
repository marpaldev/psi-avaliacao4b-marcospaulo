from flask import Flask, render_template, request

from dados import oficinas
# 3. Importe aqui as duas funções de processamento.py.
from processamento import validar_grupo, filtrar_oficinas


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def consultar():
    if request.method == "GET":
        return render_template("oficinas.html")

    texto = request.form.get("pessoas", "")
    # 3. Substitua a resposta provisória abaixo pela integração da consulta.
    # O template oficinas.html espera as variáveis resultado e erro.
    tamanho, falha = validar_grupo(texto)
    if falha is None:
        resultado = filtrar_oficinas(oficinas=oficinas, tamanho=tamanho)
        return render_template("oficinas.html", resultado=resultado, pendente=False)
    return render_template("oficinas.html", erro=falha, pendente=False)
    


if __name__ == "__main__":
    app.run()
