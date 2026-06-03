from db import db

class Jogo(db.Model):
    __tablename__ = 'jogos'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    genero = db.Column(db.String(50), nullable=False)
    desenvolvedor = db.Column(db.String(100), nullable=False)
    plataforma = db.Column(db.String(100), nullable=False)

    # Função auxiliar para transformar o objeto do banco em JSON (dicionário)
    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "desenvolvedor": self.desenvolvedor,
            "plataforma": self.plataforma
        }