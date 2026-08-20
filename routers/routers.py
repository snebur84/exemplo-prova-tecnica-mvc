from controllers.controllers import VeiculoController
from flask import Blueprint

bp = Blueprint('veiculo',__name__)

bp.add_url_rule('/', view_func=VeiculoController.index, methods=['GET'])
bp.add_url_rule('/veiculos', view_func=VeiculoController.listar, methods=['GET'])
bp.add_url_rule('/veiculos/<int:id>', view_func=VeiculoController.buscar, methods=['GET'])
bp.add_url_rule('/veiculos', view_func=VeiculoController.cadastrar, methods=['POST'])
bp.add_url_rule('/veiculos/<int:id>', view_func=VeiculoController.excluir, methods=['DELETE'])
bp.add_url_rule('/veiculos/<int:id>', view_func=VeiculoController.atualizar, methods=['PUT'])
bp.add_url_rule('/disponiveis', view_func=VeiculoController.disponiveis, methods=['GET'])
bp.add_url_rule('/veiculos/<int:id>/disponibilidade', view_func=VeiculoController.alterar_disponibilidade, methods=['PATCH'])
bp.add_url_rule('/estatisticas', view_func=VeiculoController.estatisticas, methods=['GET'])