
from flask import Flask, request, jsonify

import super_calculadora as calc
from analisador_colecoes import menu_classificar
import filtrar_estoque
from acesso.validar_acesso import menu_acesso
import relatorios

app = Flask(__name__)



ROTAS = {
    1: {
        "nome": "Super Calculadora",
        "funcao": calc.menu_calculadora
    },
    2: {
        "nome": "Analisador de coleções",
        "funcao": menu_classificar
    },
    3: {
        "nome": "Filtro de estoque",
        "funcao": filtrar_estoque.menu_estoque
    },
    4: {
        "nome": "Validador de acesso",
        "funcao": menu_acesso
    },
    5: {
        "nome": "Relatórios",
        "funcao": relatorios.relatorio_teste
    }
}



@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "sistema": "Central de Ferramentas Flask",
        "status": "online",
        "opcoes": {
            chave: valor["nome"]
            for chave, valor in ROTAS.items()
        }
    })



@app.route("/executar/<int:opcao>", methods=["POST"])
def executar(opcao):

    rota = ROTAS.get(opcao)

    if not rota:
        return jsonify({
            "status": "erro",
            "mensagem": "Opção inválida"
        }), 404

    try:
        resultado = rota["funcao"]()

        return jsonify({
            "status": "sucesso",
            "funcionalidade": rota["nome"],
            "resultado": resultado
        })

    except Exception as erro:
        return jsonify({
            "status": "erro",
            "mensagem": str(erro)
        }), 500


# =========================
# START SERVIDOR
# =========================
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )

