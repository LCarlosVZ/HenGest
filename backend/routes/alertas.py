from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from models.alerta import Alerta
from models.models_admin import db

alertas_bp = Blueprint('alertas', __name__)

@alertas_bp.route('/alertas', methods=['GET'])
@jwt_required()
def obtener_alertas():
    try:
        alertas = Alerta.query.all()
        return jsonify([alerta.to_dict() for alerta in alertas]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@alertas_bp.route('/alertas/<int:id>', methods=['PUT'])
@jwt_required()
def marcar_leida(id):
    try:
        alerta = Alerta.query.get(id)
        if not alerta:
            return jsonify({"error": "Alerta no encontrada"}), 404
            
        alerta.leida = True
        db.session.commit()
        return jsonify({"mensaje": "Alerta marcada como leída", "alerta": alerta.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
