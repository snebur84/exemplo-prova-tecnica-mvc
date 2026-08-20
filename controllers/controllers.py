from flask import jsonify, request
from models.models import Veiculo
from models.models import Veiculo
from services.services import VeiculoService

class VeiculoController:
    @staticmethod
    def index():
        try:
            veiculos = VeiculoService.consultar_veiculos()
        except ValueError as e:
            dados = e.args[0]
            if isinstance(dados, dict):
                return jsonify({"erro": dados["message"]}), dados["status_code"]
        resultado = []
        for v in veiculos:
            resultado.append({
                "id": v.id,
                "modelo": v.modelo,
                "placa": v.placa,
                "categoria": v.categoria,
                "valor_diaria": v.valor_diaria,
                "disponivel": v.disponivel
            })
        return jsonify(resultado)

    @staticmethod
    def listar():
        modelo = request.args.get("modelo")
        categoria = request.args.get("categoria")
        placa = request.args.get("placa")
        try:
            veiculos = VeiculoService.consultar_veiculos(modelo=modelo, categoria=categoria, placa=placa)
        except ValueError as e:
            dados = e.args[0]
            if isinstance(dados, dict):
                return jsonify({"erro": dados["message"]}), dados["status_code"]

        dados = []
        for v in veiculos:
            dados.append({
                "id": v.id,
                "modelo": v.modelo,
                "placa": v.placa,
                "categoria": v.categoria,
                "valor_diaria": v.valor_diaria,
                "disponivel": v.disponivel
            })
        return jsonify(dados)

    @staticmethod
    def buscar(id):
        try:
            veiculo = VeiculoService.consultar_veiculos(id=id)
        except ValueError as e:
            dados = e.args[0]
            if isinstance(dados, dict):
                return jsonify({"erro": dados["message"]}), dados["status_code"]
        return jsonify({
            "id": veiculo.id,
            "modelo": veiculo.modelo,
            "placa": veiculo.placa,
            "categoria": veiculo.categoria,
            "valor_diaria": veiculo.valor_diaria,
            "disponivel": veiculo.disponivel
        })

    @staticmethod
    def cadastrar():
        dados = request.json
        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400

        if "modelo" not in dados or len(dados["modelo"]) < 2:
            return jsonify({"erro": "Modelo inválido"}), 400

        if "placa" not in dados:
            return jsonify({"erro": "Placa obrigatória"}), 400

        placa = dados["placa"].replace("-", "").upper()

        if "valor_diaria" not in dados or float(dados["valor_diaria"]) <= 0:
            return jsonify({"erro": "Valor de diária inválido"}), 400

        try:
            veiculo = VeiculoService.cadastrar_veiculo(
                modelo=dados["modelo"],
                placa=placa,
                categoria=dados.get("categoria", "Padrão"),
                valor_diaria=float(dados["valor_diaria"]),
                disponivel=dados.get("disponivel", True)
            )
        except ValueError as e:
            dados = e.args[0]
            if isinstance(dados, dict):
                return jsonify({"erro": dados["message"]}), dados["status_code"]
        return jsonify({"mensagem": "Veículo cadastrado", "id": veiculo.id})

    @staticmethod
    def excluir(id):
        try:
            veiculo = VeiculoService.excluir_veiculo(id)
        except ValueError as e:
            dados = e.args[0]
            if isinstance(dados, dict):
                return jsonify({"erro": dados["message"]}), dados["status_code"]
        return jsonify({"mensagem": f"Veículo {veiculo.id} removido"})

    @staticmethod
    def atualizar(id):
        dados = request.json
        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400

        if "modelo" not in dados or len(dados["modelo"]) < 2:
            return jsonify({"erro": "Modelo inválido"}), 400

        if "placa" not in dados:
            return jsonify({"erro": "Placa obrigatória"}), 400

        placa = dados["placa"].replace("-", "").upper()

        if "valor_diaria" not in dados or float(dados["valor_diaria"]) <= 0:
            return jsonify({"erro": "Valor de diária inválido"}), 400

        try:
            veiculo = VeiculoService.atualizar_veiculo(
                id=id,
                modelo=dados["modelo"],
                placa=placa,
                categoria=dados.get("categoria", "Padrão"),
                valor_diaria=float(dados["valor_diaria"]),
                disponivel=dados.get("disponivel", True)
            )
        except ValueError as e:
            dados = e.args[0]
            if isinstance(dados, dict):
                return jsonify({"erro": dados["message"]}), dados["status_code"]
        return jsonify({"mensagem": "Veículo atualizado", "id": veiculo.id})

    @staticmethod
    def disponiveis():
        try:
            veiculos = VeiculoService.consultar_veiculos(disponivel=True)
        except ValueError as e:
            dados = e.args[0]
            if isinstance(dados, dict):
                return jsonify({"erro": dados["message"]}), dados["status_code"]

        lista = []
        for v in veiculos:
            lista.append({
                "id": v.id,
                "modelo": v.modelo,
                "placa": v.placa,
                "valor_diaria": v.valor_diaria
            })
        return jsonify(lista)


    @staticmethod
    def alterar_disponibilidade(id):
        try:
            veiculo = VeiculoService.alterar_disponibilidade(id)
        except ValueError as e:
            dados = e.args[0]
            if isinstance(dados, dict):
                return jsonify({"erro": dados["message"]}), dados["status_code"]
        return jsonify({"mensagem": "Veículo atualizado", "id": veiculo.id})

    @staticmethod
    def estatisticas():
        try:
            total, disponiveis, categorias = VeiculoService.estatisticas()
        except ValueError as e:
            dados = e.args[0]
            if isinstance(dados, dict):
                return jsonify({"erro": dados["message"]}), dados["status_code"]
        return jsonify({
        "total_veiculos": total,
        "disponiveis": disponiveis,
        "categorias": categorias
        })
