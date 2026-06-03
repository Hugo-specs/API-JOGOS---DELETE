from flask import Flask
from db import db
from routes.jogo_routes import jogo_routes
# Importante importar o modelo aqui para o SQLAlchemy criar a tabela no banco
from models.jogo_model import Jogo 

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///jogos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
app.register_blueprint(jogo_routes)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Cria o arquivo jogos.db automaticamente
    app.run(debug=True)