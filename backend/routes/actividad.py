from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from models.actividad import Actividad

actividad_bp = Blueprint('actividad', __name__)

@actividad_bp.route('/actividad', methods=['GET'])
@jwt_required()
def obtener_actividad():
    try:
        actividades = Actividad.query.order_by(Actividad.fecha.desc()).all()
        return jsonify([actividad.to_dict() for actividad in actividades]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
