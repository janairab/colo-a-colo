from flask import Blueprint, request, session, redirect, url_for, render_template

# Importa datetime para trabalhar com datas e horários
from datetime import datetime

# Importa a função responsável por abrir a conexão com o banco de dados
from colo_a_colo.database import get_db

# Cria um Blueprint para agrupar as rotas relacionadas à rotina
rotina_bp = Blueprint("rotina", __name__)


# Define a rota responsável pelo cadastro de uma nova rotina
# GET apresenta o formulário e POST recebe os dados enviados por ele
@rotina_bp.route("/adicionar/rotina", methods=["GET", "POST"])
def nova_rotina():

    # Verifica se o cuidador iniciou sessão
    if "id_cuidador" not in session:
        return redirect(url_for("cuidador.iniciar_sessao"))

    # Abre a conexão com a base de dados
    conn = get_db()

    try:
        # Cria um cursor para executar consultas SQL
        cursor = conn.cursor()

        # Consulta os bebês pertencentes ao cuidador autenticado
        cursor.execute("""
            SELECT id_bebe, nome
            FROM bebe
            WHERE id_cuidador = ?
            ORDER BY nome
        """, (session["id_cuidador"],))

        # Armazena a lista de bebês encontrados
        bebes = cursor.fetchall()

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

        # Armazena os dados enviados pelo formulário
        dados_formulario = (
            request.form.to_dict() if request.method == "POST" else {}
        )

        # Apresenta novamente o formulário com os dados e a mensagem de erro
        def apresentar_formulario(erro=None):
            return render_template(
                "rotina.html",
                bebes=bebes,
                data_minima_html=data_minima_html,
                data_maxima_html=data_maxima_html,
                id_bebe=dados_formulario.get("id_bebe", ""),
                data_hora=dados_formulario.get(
                    "data_hora", data_maxima_html
                ),
                tipo_registro=dados_formulario.get("tipo_registro", ""),
                notas=dados_formulario.get("notas", ""),
                erro=erro
            ), 400 if erro else 200

        # Verifica se o formulário foi enviado
        if request.method == "POST":

            # Recebe o ID do bebê e valida se é um número inteiro
            try:
                id_bebe = int(dados_formulario.get("id_bebe", ""))

            # Apresenta um erro caso o ID não seja válido
            except (ValueError, TypeError):
                return apresentar_formulario("Bebê inválido")

            # Verifica se o bebê pertence ao cuidador que iniciou a sessão
            cursor.execute("""
                SELECT id_bebe
                FROM bebe
                WHERE id_bebe = ? AND id_cuidador = ?
            """, (id_bebe, session["id_cuidador"]))

            bebe = cursor.fetchone()

            # Impede o registro caso o bebê não pertença ao cuidador
            if not bebe:
                return apresentar_formulario("Bebê inválido")

            # Recebe e converte a data e a hora informadas no formulário
            try:
                data_hora = datetime.fromisoformat(
                    dados_formulario.get("data_hora", "")
                )

            # Apresenta um erro caso a data ou a hora sejam inválidas
            except (ValueError, TypeError):
                return apresentar_formulario("Data e hora inválidas")

            # Obtém novamente a data e a hora atuais para realizar as validações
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

            # Recebe o tipo de registro escolhido pelo cuidador
            tipo_registro = dados_formulario.get(
                "tipo_registro", ""
            ).strip()

            # Recebe as observações e remove espaços desnecessários
            notas = dados_formulario.get("notas", "").strip() or None

            # Define os destinos permitidos para cada tipo de registro
            destinos = {
                "alimentacao": "alimentacao.nova_alimentacao",
                "sono": "sono.novo_sono",
                "banho": "banho.novo_banho",
                "fralda": "fralda.nova_fralda"
            }

            # Verifica se o tipo de registro informado é permitido
            if tipo_registro not in destinos:
                return apresentar_formulario("Tipo de registro inválido")

            # Encaminha o cuidador para o formulário específico do registro escolhido
            # Os dados iniciais são enviados como parâmetros da URL
            return redirect(url_for(
                destinos[tipo_registro],
                id_bebe=id_bebe,
                data_hora=data_hora.isoformat(timespec="minutes"),
                notas=notas or ""
            ))

        # Apresenta o formulário de criação de rotina
        return apresentar_formulario()

    finally:
        # Fecha a conexão com a base de dados
        conn.close()
        