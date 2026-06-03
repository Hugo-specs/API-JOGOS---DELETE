from flask import Blueprint
from controllers.jogo_controller import (
    listar_jogos_controller,
    buscar_jogo_por_id_controller,
    cadastrar_jogo_controller,
    atualizar_jogo_controller,
    excluir_jogo_controller
)

jogo_routes = Blueprint('jogo_routes', __name__)

@jogo_routes.route('/jogos', methods=['GET'])
def listar_jogos():
    return listar_jogos_controller()

@jogo_routes.route('/jogos/<int:id>', methods=['GET'])
def buscar_jogo(id):
    return buscar_jogo_por_id_controller(id)

@jogo_routes.route('/jogos', methods=['POST'])
def cadastrar_jogo():
    return cadastrar_jogo_controller()

@jogo_routes.route('/jogos/<int:id>', methods=['PUT'])
def atualizar_jogo(id):
    return atualizar_jogo_controller(id)

@jogo_routes.route('/jogos/<int:id>', methods=['DELETE'])
def excluir_jogo(id):
    return excluir_jogo_controller(id)