from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from models.configuracion import Configuracion
from models.models_admin import db

configuracion_bp = Blueprint('configuracion', __name__)

@configuracion_bp.route('/configuracion', methods=['GET'])
@jwt_required()
def obtener_configuracion():
    try:
        config = Configuracion.query.first()
        if not config:
            # Crear por defecto
            config = Configuracion(nombre_sistema="HENGEST", email_contacto="admin@hengest.com")
            db.session.add(config)
            db.session.commit()
            
        return jsonify(config.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@configuracion_bp.route('/configuracion', methods=['PUT'])
@jwt_required()
def actualizar_configuracion():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No se enviaron datos"}), 400

        config = Configuracion.query.first()
        if not config:
            config = Configuracion(nombre_sistema="HENGEST", email_contacto="admin@hengest.com")
            db.session.add(config)

        if 'nombre_sistema' in data:
            config.nombre_sistema = data['nombre_sistema']
        if 'email_contacto' in data:
            config.email_contacto = data['email_contacto']

        db.session.commit()
        return jsonify({"mensaje": "Configuración actualizada", "configuracion": config.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
