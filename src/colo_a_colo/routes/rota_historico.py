
# Importa os recursos necessários do Flask
from flask import (
    Blueprint,
    request,
    session,
    redirect,
    url_for,
    render_template
)

# Importa recursos para trabalhar com datas e horários
from datetime import datetime, date

# Importa a classe responsável pelas consultas dos bebês
from colo_a_colo.domain.bebe import Bebe

# Importa a função responsável por abrir a conexão com o banco de dados
from colo_a_colo.database import get_db


# Cria um Blueprint para agrupar as rotas do histórico
historico_bp = Blueprint("historico", __name__)


# Define a rota responsável pela consulta do histórico diário
@historico_bp.route("/consultar/historico")
def consultar_historico():

    # Verifica se o cuidador iniciou sessão
    if "id_cuidador" not in session:
        return redirect(url_for("cuidador.iniciar_sessao"))

    # Abre a conexão com a base de dados
    conn = get_db()

    try:
        # Obtém o ID do cuidador autenticado
        id_cuidador = session["id_cuidador"]

        # Consulta os bebês pertencentes ao cuidador
        bebes = Bebe.consultar_bebes(conn, id_cuidador)

        # Obtém a data informada ou utiliza a data atual
        data_selecionada = request.args.get(
            "data",
            date.today().isoformat()
        )

        # Inicializa a mensagem de erro
        erro = None

        # Valida a data informada
        try:
            data_selecionada = date.fromisoformat(
                data_selecionada
            ).isoformat()

        # Utiliza a data atual caso a data informada seja inválida
        except (ValueError, TypeError):
            data_selecionada = date.today().isoformat()
            erro = "A data informada é inválida"

        # Obtém o ID do bebê informado na URL
        id_bebe_informado = request.args.get("id_bebe")

        # Verifica se foi informado algum bebê
        if id_bebe_informado in (None, ""):

            # Seleciona o primeiro bebê quando nenhum foi informado
            id_bebe_selecionado = (
                bebes[0]["id_bebe"] if bebes else None
            )

        else:
            # Tenta converter o ID informado para inteiro
            try:
                id_bebe_selecionado = int(id_bebe_informado)

            except ValueError:
                id_bebe_selecionado = None
                erro = "Bebê inválido"

        # Inicializa a lista de registros
        registros = []

        # Verifica se o bebê foi selecionado
        if id_bebe_selecionado is not None:

            # Verifica se o bebê pertence ao cuidador autenticado
            bebe_pertence_ao_cuidador = any(
                bebe["id_bebe"] == id_bebe_selecionado
                for bebe in bebes
            )

            # Impede a consulta de bebês que não pertencem ao cuidador
            if not bebe_pertence_ao_cuidador:
                id_bebe_selecionado = None
                erro = "Bebê inválido"

            else:
                # Cria um cursor para executar a consulta SQL
                cursor = conn.cursor()

                # Busca os registros e seus respectivos detalhes
                cursor.execute("""
                    SELECT
                        rotina.id_rotina,
                        rotina.tipo_registro,
                        rotina.data_hora,
                        alimentacao.tipo_alimentacao,
                        alimentacao.alimento,
                        alimentacao.fim_amamentacao,
                        alimentacao.quantidade,
                        alimentacao.ml_ou_g,
                        alimentacao.mama_lados,
                        alimentacao.aceitacao,
                        sono.fim_sono,
                        fralda.xixi,
                        fralda.coco,
                        COALESCE(
                            alimentacao.notas,
                            sono.notas,
                            banho.notas,
                            fralda.notas
                        ) AS notas
                    FROM registro_diario
                    JOIN rotina
                        ON rotina.id_registro_diario =
                           registro_diario.id_registro_diario
                    LEFT JOIN alimentacao
                        ON alimentacao.id_rotina = rotina.id_rotina
                    LEFT JOIN sono
                        ON sono.id_rotina = rotina.id_rotina
                    LEFT JOIN banho
                        ON banho.id_rotina = rotina.id_rotina
                    LEFT JOIN fralda
                        ON fralda.id_rotina = rotina.id_rotina
                    WHERE registro_diario.id_bebe = ?
                      AND registro_diario.data = ?
                    ORDER BY rotina.data_hora ASC, rotina.id_rotina ASC
                """, (id_bebe_selecionado, data_selecionada))

                # Armazena os registros encontrados
                registros = cursor.fetchall()

                # Fecha o cursor após concluir a consulta
                cursor.close()

        # Prepara os registros para apresentar a duração do sono
        registros_formatados = []

        for registro in registros:

            # Converte o registro em dicionário para acrescentar informações
            dados = dict(registro)

            # Inicializa a duração do sono
            dados["duracao_sono"] = None

            # Calcula a duração somente para registros de sono
            if dados["tipo_registro"] == "sono":

                # Verifica se o sono possui horário de término
                if dados["fim_sono"]:

                    # Converte os horários para objetos datetime
                    inicio = datetime.fromisoformat(
                        dados["data_hora"]
                    )

                    fim = datetime.fromisoformat(
                        dados["fim_sono"]
                    )

                    # Calcula a diferença entre o início e o fim do sono
                    segundos = int(
                        (fim - inicio).total_seconds()
                    )

                    # Verifica se o horário final é posterior ao inicial
                    if segundos >= 0:

                        # Converte a duração para horas e minutos
                        horas, resto = divmod(segundos, 3600)
                        minutos = resto // 60

                        # Formata a duração para apresentação
                        dados["duracao_sono"] = (
                            f"{horas}h {minutos}min"
                        )

                    else:
                        dados["duracao_sono"] = "Horário inválido"

                else:
                    # Identifica o sono que ainda está em andamento
                    dados["duracao_sono"] = "Em andamento"

            # Adiciona o registro formatado à lista
            registros_formatados.append(dados)

        # Substitui os registros originais pelos formatados
        registros = registros_formatados

        # Apresenta a página do histórico diário
        return render_template(
            "historico.html",
            bebes=bebes,
            id_bebe_selecionado=id_bebe_selecionado,
            data_selecionada=data_selecionada,
            registros=registros,
            erro=erro
        )

    finally:
        # Fecha a conexão com a base de dados
        conn.close()
