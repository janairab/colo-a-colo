from datetime import date
from flask import Blueprint, request, session, redirect, url_for, render_template

from colo_a_colo.database import get_db
from colo_a_colo.domain.bebe import Bebe


# Cria um Blueprint para agrupar as rotas relacionadas aos bebês
bebe_bp = Blueprint("bebe", __name__)


# Define a rota responsável pelo cadastro de um novo bebê
# GET apresenta o formulário e POST recebe os dados enviados por ele
@bebe_bp.route("/novo/bebe", methods=["GET", "POST"])
def novo_bebe():

    # Verifica se o cuidador iniciou sessão
    if "id_cuidador" not in session:
        return redirect(url_for("cuidador.iniciar_sessao"))

    # Obtém a data atual para limitar o campo de nascimento
    hoje = date.today().isoformat()

    # Verifica se o formulário foi enviado
    if request.method == "POST":

        # Recebe os dados enviados pelo formulário
        nome = request.form.get("nome", "").strip().title()
        genero = request.form.get("genero", "")
        data_nascimento = request.form.get("data_nascimento", "")

        # Verifica se todos os campos obrigatórios foram preenchidos
        if not nome or not genero or not data_nascimento:
            return render_template(
                "bebe.html",
                erro="Preencha todos os campos obrigatórios.",
                hoje=hoje
            )

        # Verifica se o gênero corresponde a uma opção permitida
        if genero not in ("Feminino", "Masculino"):
            return render_template(
                "bebe.html",
                erro="Selecione um gênero válido.",
                hoje=hoje
            )

        # Verifica se a data de nascimento é válida
        try:
            data_nascimento_convertida = date.fromisoformat(
                data_nascimento
            )

        except ValueError:
            return render_template(
                "bebe.html",
                erro="Informe uma data de nascimento válida.",
                hoje=hoje
            )

        # Impede o cadastro de uma data futura
        if data_nascimento_convertida > date.today():
            return render_template(
                "bebe.html",
                erro="A data de nascimento não pode ser futura.",
                hoje=hoje
            )

        # Obtém o ID do cuidador que iniciou sessão
        id_cuidador = session["id_cuidador"]

        # Abre a conexão com a base de dados
        conn = get_db()

        try:
            # Chama o método da classe Bebe para guardar os dados
            Bebe.registrar_bebe(
                conn,
                nome,
                genero,
                data_nascimento,
                id_cuidador
            )

        finally:
            # Fecha a conexão mesmo se ocorrer algum erro
            conn.close()

        # Apresenta a página de confirmação após o cadastro
        return render_template("bebe_sucesso.html")

    # Apresenta o formulário quando a página é acessada pelo método GET
    return render_template(
        "bebe.html",
        hoje=hoje
    )

# Define a rota responsável pela consulta dos bebês do cuidador
@bebe_bp.route("/consultar/bebes", methods=["GET"])
def consultar_bebes():

    # Verifica se o cuidador iniciou sessão
    if "id_cuidador" not in session:
        return redirect(url_for("cuidador.iniciar_sessao"))

    # Abre a conexão com a base de dados
    conn = get_db()

    try:
        # Consulta apenas os bebês pertencentes ao cuidador autenticado
        bebes = Bebe.consultar_bebes(
            conn,
            session["id_cuidador"]
        )

        # Apresenta os bebês através de um template HTML
        return render_template(
            "consultar_bebes.html",
            bebes=bebes
        )

    finally:
        # Fecha a conexão após a consulta
        conn.close()
