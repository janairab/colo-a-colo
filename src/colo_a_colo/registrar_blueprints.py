# Importa os Blueprints de cada módulo de rotas
from colo_a_colo.routes.rota_cuidador import cuidador_bp
from colo_a_colo.routes.rota_bebe import bebe_bp
from colo_a_colo.routes.rota_alimentacao import alimentacao_bp
from colo_a_colo.routes.rota_banho import banho_bp
from colo_a_colo.routes.rota_fralda import fralda_bp
from colo_a_colo.routes.rota_sono import sono_bp
from colo_a_colo.routes.rota_rotina import rotina_bp

# Importa o Blueprint responsável pela consulta do histórico
from colo_a_colo.routes.rota_historico import historico_bp


# Registra os Blueprints utilizados pela aplicação
def registrar_blueprints(app):

    # Agrupa os Blueprints em uma única estrutura
    blueprints = (
        cuidador_bp,
        bebe_bp,
        alimentacao_bp,
        banho_bp,
        fralda_bp,
        sono_bp,
        rotina_bp,
        historico_bp
    )

    # Registra cada Blueprint na aplicação
    for blueprint in blueprints:
        app.register_blueprint(blueprint)
