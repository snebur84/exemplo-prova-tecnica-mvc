from flask import Flask
from database import db
from routers.routers import bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///locadora.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(bp)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)