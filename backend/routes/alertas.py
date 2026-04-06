from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from backend.models import db, AlertaSistema

alertas_bp = Blueprint('alertas', __name__)

@alertas_bp.route('/alertas', methods=['GET'])
@jwt_required()
def obtener_alertas():
    try:
        alertas = AlertaSistema.query.order_by(AlertaSistema.creada_en.desc()).all()
        return jsonify([alerta.to_dict() for alerta in alertas]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@alertas_bp.route('/alertas/<int:id>', methods=['PUT'])
@jwt_required()
def marcar_leida(id):
    try:
        alerta = AlertaSistema.query.get(id)
        if not alerta:
            return jsonify({"error": "Alerta no encontrada"}), 404
            
        alerta.leida = True
        db.session.commit()
        return jsonify({"mensaje": "Alerta marcada como leída", "alerta": alerta.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
