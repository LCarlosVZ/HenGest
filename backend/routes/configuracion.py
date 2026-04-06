from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from backend.models import db, ConfiguracionSistema

configuracion_bp = Blueprint('configuracion', __name__)

@configuracion_bp.route('/configuracion', methods=['GET'])
@jwt_required()
def obtener_configuracion():
    try:
        # Intentar obtener las configuraciones clave-valor
        configs = ConfiguracionSistema.query.all()
        
        # Mapear a un objeto simple para el frontend
        config_dict = {c.clave: c.valor for c in configs}
        
        # Asegurar valores por defecto si no existen
        if 'nombre_sistema' not in config_dict:
            config_dict['nombre_sistema'] = "HENGEST"
        if 'email_contacto' not in config_dict:
            config_dict['email_contacto'] = "admin@hengest.com"
            
        return jsonify(config_dict), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@configuracion_bp.route('/configuracion', methods=['PUT'])
@jwt_required()
def actualizar_configuracion():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No se enviaron datos"}), 400

        for clave, valor in data.items():
            config = ConfiguracionSistema.query.filter_by(clave=clave).first()
            if config:
                config.valor = str(valor)
            else:
                nueva_config = ConfiguracionSistema(clave=clave, valor=str(valor))
                db.session.add(nueva_config)

        db.session.commit()
        return jsonify({"mensaje": "Configuración actualizada"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
