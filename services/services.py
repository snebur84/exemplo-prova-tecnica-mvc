from repositories.repositories import VeiculoRepository

class VeiculoService():
    @staticmethod
    def consultar_veiculos(modelo=None, categoria=None, placa=None, disponivel=None, id=None):
        if id is not None:
            veiculos = VeiculoRepository.consulta_id(id)
        elif any([modelo, categoria, placa, disponivel is not None]):
            veiculos = VeiculoRepository.consulta_filtro(
                modelo=modelo, 
                categoria=categoria, 
                placa=placa, 
                disponivel=disponivel
            )
        else:
            veiculos = VeiculoRepository.consulta_veiculo()

        if not veiculos:
            raise ValueError({"message": "Nenhum veículo encontrado", "status_code": 404})

        return veiculos
    
    @staticmethod
    def cadastrar_veiculo(**kwargs):
        placa = kwargs.get("placa")
        existe = VeiculoService.consultar_veiculos(placa=placa)
        if existe:
            raise ValueError({"message": "Placa já cadastrada", "status_code": 400})
        veiculo = VeiculoRepository.insere_veiculo(kwargs)
        if veiculo is None:
            raise ValueError({"message": "Não foi possível cadastrar o veiculo", "status_code": 400})
        return veiculo

    @staticmethod
    def atualizar_veiculo(id, **kwargs):
        existe = VeiculoRepository.consulta_id(id)
        if existe is None:
            raise ValueError({"message": "Nenhum veículo encontrado", "status_code": 404})
        veiculo = VeiculoRepository.atualiza_veiculo(id, kwargs)
        if veiculo is None:
            raise ValueError({"message": "Não foi possível atualizar o veiculo", "status_code": 400})
        return veiculo

    @staticmethod
    def alterar_disponibilidade(id):
        existe = VeiculoRepository.consulta_id(id)
        if existe is None:
            raise ValueError({"message": "Nenhum veículo encontrado", "status_code": 404})
        if existe.disponivel is True:
            veiculo = VeiculoRepository.atualiza_veiculo(id, {"disponivel": False})
        else:
            veiculo = VeiculoRepository.atualiza_veiculo(id, {"disponivel": True})
        if veiculo is None:
            raise ValueError({"message": "Não foi possível atualizar a disponibilidade do veiculo", "status_code": 400})
        return veiculo

    @staticmethod
    def excluir_veiculo(id):
        existe = VeiculoRepository.consulta_id(id)
        if existe is None:
            raise ValueError({"message": "Nenhum veículo encontrado", "status_code": 404})
        veiculo = VeiculoRepository.deleta_veiculo(id)
        if veiculo is None:
            raise ValueError({"message": "Não foi possível excluir o veiculo", "status_code": 400})
        return veiculo

    @staticmethod
    def estatisticas():
        return VeiculoRepository.conta_itens()