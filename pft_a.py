from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///locadora.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Veiculo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    modelo = db.Column(db.String(100), nullable=False)
    placa = db.Column(db.String(20), unique=True, nullable=False)
    categoria = db.Column(db.String(80), nullable=False)
    valor_diaria = db.Column(db.Float, nullable=False)
    disponivel = db.Column(db.Boolean, default=True)


with app.app_context():
    db.create_all()

@app.route("/")
def index():
    veiculos = Veiculo.query.order_by(Veiculo.modelo).all()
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

@app.route("/veiculos", methods=["GET"])
def listar():
    modelo = request.args.get("modelo")
    categoria = request.args.get("categoria")

    if modelo:
        veiculos = Veiculo.query.filter(Veiculo.modelo.like(f"%{modelo}%")).all()
    elif categoria:
        veiculos = Veiculo.query.filter_by(categoria=categoria).all()
    else:
        veiculos = Veiculo.query.all()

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

@app.route("/veiculos/<int:id>")
def buscar(id):
    veiculo = Veiculo.query.get(id)
    if not veiculo:
        return jsonify({"erro": "Veículo não encontrado"}), 404

    return jsonify({
        "id": veiculo.id,
        "modelo": veiculo.modelo,
        "placa": veiculo.placa,
        "categoria": veiculo.categoria,
        "valor_diaria": veiculo.valor_diaria,
        "disponivel": veiculo.disponivel
    })

@app.route("/veiculos", methods=["POST"])
def cadastrar():
    dados = request.json
    if not dados:
        return jsonify({"erro": "JSON inválido"}), 400

    if "modelo" not in dados or len(dados["modelo"]) < 2:
        return jsonify({"erro": "Modelo inválido"}), 400

    if "placa" not in dados:
        return jsonify({"erro": "Placa obrigatória"}), 400

    placa = dados["placa"].replace("-", "").upper()
    existe = Veiculo.query.filter_by(placa=placa).first()
    if existe:
        return jsonify({"erro": "Placa já cadastrada"}), 400

    if "valor_diaria" not in dados or float(dados["valor_diaria"]) <= 0:
        return jsonify({"erro": "Valor de diária inválido"}), 400

    veiculo = Veiculo()
    veiculo.modelo = dados["modelo"]
    veiculo.placa = placa
    veiculo.categoria = dados.get("categoria", "Padrão")
    veiculo.valor_diaria = float(dados["valor_diaria"])
    veiculo.disponivel = dados.get("disponivel", True)

    db.session.add(veiculo)
    db.session.commit()

    return jsonify({"mensagem": "Veículo cadastrado", "id": veiculo.id})

@app.route("/veiculos/<int:id>", methods=["PUT"])
def atualizar(id):
    veiculo = Veiculo.query.get(id)
    if veiculo is None:
        return jsonify({"erro": "Veículo não encontrado"}), 404

    dados = request.json
    if "modelo" in dados:
        if len(dados["modelo"]) < 2:
            return jsonify({"erro": "Modelo inválido"}), 400
        veiculo.modelo = dados["modelo"]

    if "placa" in dados:
        placa = dados["placa"].replace("-", "").upper()
        outro = Veiculo.query.filter_by(placa=placa).first()
        if outro and outro.id != veiculo.id:
            return jsonify({"erro": "Placa já utilizada"}), 400
        veiculo.placa = placa

    if "categoria" in dados:
        veiculo.categoria = dados["categoria"]

    if "valor_diaria" in dados:
        if float(dados["valor_diaria"]) <= 0:
            return jsonify({"erro": "Valor de diária inválido"}), 400
        veiculo.valor_diaria = float(dados["valor_diaria"])

    if "disponivel" in dados:
        veiculo.disponivel = dados["disponivel"]

    db.session.commit()
    return jsonify({"mensagem": "Veículo atualizado"})

@app.route("/veiculos/<int:id>", methods=["DELETE"])
def excluir(id):
    veiculo = Veiculo.query.get(id)
    if veiculo is None:
        return jsonify({"erro": "Veículo não encontrado"}), 404

    db.session.delete(veiculo)
    db.session.commit()
    return jsonify({"mensagem": "Veículo removido"})

@app.route("/disponiveis")
def disponiveis():
    veiculos = Veiculo.query.filter_by(disponivel=True).order_by(Veiculo.modelo).all()
    lista = []
    for v in veiculos:
        lista.append({
            "id": v.id,
            "modelo": v.modelo,
            "placa": v.placa,
            "valor_diaria": v.valor_diaria
        })
    return jsonify(lista)


@app.route("/veiculos/<int:id>/disponibilidade", methods=["PATCH"])
def alterar_disponibilidade(id):
    veiculo = Veiculo.query.get(id)
    if veiculo is None:
        return jsonify({"erro": "Veículo não encontrado"}), 404

    veiculo.disponivel = not veiculo.disponivel
    db.session.commit()

    return jsonify({"mensagem": "Status alterado", "disponivel": veiculo.disponivel})

@app.route("/estatisticas")
def estatisticas():
    total = Veiculo.query.count()
    disponiveis = Veiculo.query.filter_by(disponivel=True).count()
    categorias = db.session.query(Veiculo.categoria).distinct().count()

    return jsonify({
        "total_veiculos": total,
        "disponiveis": disponiveis,
        "categorias": categorias
    })


if __name__ == "__main__":
    app.run(debug=True)