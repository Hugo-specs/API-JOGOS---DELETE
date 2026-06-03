from flask import jsonify, request
from db import db
from models.jogo_model import Jogo

def listar_jogos_controller():
    jogos = Jogo.query.all()
    return jsonify([jogo.to_dict() for jogo in jogos]), 200

def buscar_jogo_por_id_controller(id):
    jogo = Jogo.query.get(id)
    if not jogo:
        return jsonify({"erro": "Jogo não encontrado"}), 404
    return jsonify(jogo.to_dict()), 200

def cadastrar_jogo_controller():
    data = request.get_json()
    
    # Validação simples
    if not data or not all(k in data for k in ('titulo', 'genero', 'desenvolvedor', 'plataforma')):
        return jsonify({"erro": "Dados incompletos"}), 400

    novo_jogo = Jogo(
        titulo=data['titulo'],
        genero=data['genero'],
        desenvolvedor=data['desenvolvedor'],
        plataforma=data['plataforma']
    )
    db.session.add(novo_jogo)
    db.session.commit()
    return jsonify(novo_jogo.to_dict()), 201

def atualizar_jogo_controller(id):
    jogo = Jogo.query.get(id)
    if not jogo:
        return jsonify({"erro": "Jogo não encontrado"}), 404
    
    data = request.get_json()
    jogo.titulo = data.get('titulo', jogo.titulo)
    jogo.genero = data.get('genero', jogo.genero)
    jogo.desenvolvedor = data.get('desenvolvedor', jogo.desenvolvedor)
    jogo.plataforma = data.get('plataforma', jogo.plataforma)
    
    db.session.commit()
    return jsonify(jogo.to_dict()), 200

def excluir_jogo_controller(id):
    jogo = Jogo.query.get(id)
    if not jogo:
        return jsonify({"erro": "Jogo não encontrado"}), 404
    
    db.session.delete(jogo)
    db.session.commit()
    return jsonify({"mensagem": f"Jogo '{jogo.titulo}' excluído com sucesso!"}), 200