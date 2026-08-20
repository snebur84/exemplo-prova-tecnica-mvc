from models.models import Veiculo
from database import db

class VeiculoRepository():
    @staticmethod
    def consulta_veiculo():
        return Veiculo.query.order_by(Veiculo.modelo).all()

    @staticmethod
    def consulta_id(id):
        return Veiculo.query.get(id)

    @staticmethod
    def consulta_filtro(modelo=None, categoria=None, placa=None, disponivel=None):
        query = Veiculo.query
        
        if modelo:
            query = query.filter(Veiculo.modelo.like(f"%{modelo}%"))
        if categoria:
            query = query.filter(Veiculo.categoria == categoria)
        if placa:
            query = query.filter(Veiculo.placa == placa)
        if disponivel is not None:
            query = query.filter(Veiculo.disponivel == disponivel)
            
        return query.all()

    @staticmethod
    def insere_veiculo(kwargs):
        veiculo = Veiculo(**kwargs)
        db.session.add(veiculo)
        db.session.commit()
        return veiculo

    @staticmethod
    def atualiza_veiculo(id, kwargs):
        veiculo = Veiculo.query.get(id)
        if veiculo is None:
            return None
        for key, value in kwargs.items():
            setattr(veiculo, key, value)
        db.session.commit()
        return veiculo

    @staticmethod
    def deleta_veiculo(id):
        veiculo = Veiculo.query.get(id)
        db.session.delete(veiculo)
        db.session.commit()
        return veiculo

    @staticmethod
    def conta_itens():
        total = Veiculo.query.count()
        disponiveis = Veiculo.query.filter_by(disponivel=True).count()
        categorias = db.session.query(Veiculo.categoria).distinct().count()
        return total, disponiveis, categorias