# Importa os recursos necessários do Flask
from flask import Blueprint, request, session, redirect, url_for, render_template

# Importa datetime para trabalhar com datas e horários
from datetime import datetime

# Importa a função responsável por abrir a conexão com o banco de dados
from colo_a_colo.database import get_db

# Importa a classe responsável pelas consultas relacionadas aos bebês
from colo_a_colo.domain.bebe import Bebe

# Importa a classe responsável pelos registros de fralda
from colo_a_colo.domain.fralda import Fralda

# Importa a função responsável pelo registro genérico de rotinas
from colo_a_colo.services.serv_rotina import registrar_evento_completo

# Cria um Blueprint para agrupar as rotas relacionadas à fralda
fralda_bp = Blueprint("fralda", __name__)


# Define a rota para registrar uma fralda
# GET apresenta o formulário e POST recebe os dados enviados
@fralda_bp.route("/novo/fralda", methods=["GET", "POST"])
def nova_fralda():

    # Verifica se existe um cuidador com sessão iniciada
    if "id_cuidador" not in session:
        return redirect(url_for("cuidador.iniciar_sessao"))

    # Recebe os dados enviados pela rota de rotina
    id_bebe = request.args.get("id_bebe")
    data_hora = request.args.get("data_hora")
    notas = request.args.get("notas", "")

    # Guarda os dados enviados pelo formulário para preservar em caso de erro
    dados_formulario = request.form.to_dict() if request.method == "POST" else {}

    # Recebe as eliminações selecionadas no formulário
    tipos_eliminacao = request.form.getlist("tipo_eliminacao") if request.method == "POST" else []

    # Abre a conexão com o banco de dados
    conn = get_db()

    try:

        # Obtém a data e a hora atuais
        agora = datetime.now()

        # Calcula a data mínima permitida, considerando o último ano
        try:
            data_minima = agora.replace(year=agora.year - 1)

        # Corrige a data caso o ano anterior não tenha 29 de fevereiro
        except ValueError:
            data_minima = agora.replace(
                year=agora.year - 1,
                day=28
            )

        # Converte as datas para o formato aceito pelo campo datetime-local do HTML
        data_minima_html = data_minima.strftime("%Y-%m-%dT%H:%M")
        data_maxima_html = agora.strftime("%Y-%m-%dT%H:%M")

        # Consulta os bebês pertencentes ao cuidador que iniciou a sessão
        bebes = Bebe.consultar_bebes(conn, session["id_cuidador"])

        # Verifica se o cuidador já possui algum bebê cadastrado
        if not bebes:
            return """
            <h1>Registrar fralda</h1>
            <p>Você ainda não tem bebês cadastrados</p>
            <a href="/novo/bebe">Registrar bebê</a>
            """

        # Define a função responsável por apresentar o formulário
        def apresentar_formulario(erro=None):

            # Carrega o formulário com os dados recebidos ou preenchidos
            return render_template(
                "fralda.html",
                bebes=bebes,
                data_minima_html=data_minima_html,
                data_maxima_html=data_maxima_html,
                id_bebe=dados_formulario.get("id_bebe", id_bebe),
                data_hora=dados_formulario.get("data_hora", data_hora or ""),
                notas=dados_formulario.get("notas", notas or ""),
                tipos_eliminacao=tipos_eliminacao,
                erro=erro
            ), 400 if erro else 200

        # Verifica se o formulário foi enviado
        if request.method == "POST":

            # Recebe o ID do bebê e valida se é um número inteiro
            try:
                id_bebe = int(request.form.get("id_bebe", ""))

            # Apresenta um erro caso o ID não seja válido
            except (ValueError, TypeError):
                return apresentar_formulario("Bebê inválido")

            # Verifica se o bebê pertence ao cuidador que iniciou a sessão
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id_bebe
                FROM bebe
                WHERE id_bebe = ? AND id_cuidador = ?
            """, (id_bebe, session["id_cuidador"]))

            # Recebe o resultado da consulta
            bebe = cursor.fetchone()

            # Impede o registro caso o bebê não pertença ao cuidador
            if not bebe:
                return apresentar_formulario("Bebê inválido")

            # Recebe e converte a data e a hora informadas no formulário
            try:
                data_hora = datetime.fromisoformat(
                    request.form.get("data_hora", "")
                )

            # Apresenta um erro caso a data ou a hora sejam inválidas
            except (ValueError, TypeError):
                return apresentar_formulario("Data e hora inválidas")

            # Atualiza a data e a hora atuais para realizar as validações
            agora = datetime.now()

            # Calcula o limite inferior do último ano
            try:
                limite_inferior = agora.replace(year=agora.year - 1)

            # Corrige a data caso o ano anterior não tenha 29 de fevereiro
            except ValueError:
                limite_inferior = agora.replace(
                    year=agora.year - 1,
                    day=28
                )

            # Verifica se a data está dentro do período permitido
            # A data não pode ser anterior ao limite nem posterior ao momento atual
            if not limite_inferior <= data_hora <= agora:
                return apresentar_formulario(
                    "A data deve estar dentro do último ano e não pode ser futura"
                )

            # Verifica se os valores recebidos são opções permitidas
            if not set(tipos_eliminacao).issubset({"xixi", "coco"}):
                return apresentar_formulario("Opção de eliminação inválida")

            # Verifica se pelo menos uma opção foi selecionada
            if not tipos_eliminacao:
                return apresentar_formulario("Selecione xixi, cocô ou ambos")

            # Verifica quais eliminações foram selecionadas
            xixi = "xixi" in tipos_eliminacao
            coco = "coco" in tipos_eliminacao

            # Recebe as observações e remove espaços desnecessários
            notas = request.form.get("notas", "").strip() or None

            # Registra a fralda e a rotina na mesma transação
            registrar_evento_completo(
                conn,
                id_bebe,
                "fralda",
                data_hora,
                Fralda.registrar_fralda,
                xixi,
                coco,
                notas
            )

            # Apresenta a confirmação depois de salvar a fralda
            return """
            <h1>Fralda registrada com sucesso!</h1>

            <a href="/novo/fralda">Registrar outra fralda</a>
            <br><br>
            <a href="/">Voltar à página inicial</a>
            """

        # Carrega o formulário para registrar uma fralda
        return apresentar_formulario()

    # Garante que a conexão com o banco de dados seja fechada
    finally:
        conn.close()
