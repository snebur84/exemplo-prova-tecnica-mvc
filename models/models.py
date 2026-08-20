from database import db

class Veiculo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    modelo = db.Column(db.String(100), nullable=False)
    placa = db.Column(db.String(20), unique=True, nullable=False)
    categoria = db.Column(db.String(80), nullable=False)
    valor_diaria = db.Column(db.Float, nullable=False)
    disponivel = db.Column(db.Boolean, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "modelo": self.modelo,
            "placa": self.placa,
            "categoria": self.categoria,
            "valor_diaria": self.valor_diaria,
            "disponivel": self.disponivel
        }