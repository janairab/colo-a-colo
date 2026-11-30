import os
import secrets
from flask import Flask, render_template, session

# Importa a função responsável pelo registro das rotas
from colo_a_colo.registrar_blueprints import registrar_blueprints
from colo_a_colo.database import criar_tabelas

app = Flask(__name__)

# Registra os Blueprints da aplicação
registrar_blueprints(app)

# Chave de sessão aleatória, gerada a cada arranque
app.secret_key = secrets.token_hex(32)

@app.route("/", methods=["GET"])
def pagina_inicial():

    mensagem = session.pop("mensagem", "")

    return render_template(
        "pagina_inicial.html",
        mensagem=mensagem
    )

if __name__ == "__main__":

    # Cria as tabelas necessárias no banco de dados
    criar_tabelas()

    # Verifica se o modo de depuração está ativado
    # através da variável de ambiente FLASK_DEBUG
    modo_debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"

    # Inicia o servidor Flask
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=modo_debug
    )
