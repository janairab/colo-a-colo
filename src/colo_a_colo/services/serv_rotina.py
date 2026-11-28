from colo_a_colo.domain.rotina import Rotina


# Registra um evento e os seus detalhes na mesma transação
def registrar_evento_completo(
    conn,
    id_bebe,
    tipo_registro,
    data_hora,
    funcao_registro,
    *dados
):

    # Garante que os registros sejam confirmados juntos
    with conn:

        # Registra a rotina e recebe o ID criado
        id_rotina = Rotina.registrar_rotina(
            conn,
            id_bebe,
            tipo_registro,
            data_hora
        )

        # Registra os detalhes específicos do evento
        funcao_registro(conn, id_rotina, *dados)

    # Devolve o ID da rotina criada
    return id_rotina