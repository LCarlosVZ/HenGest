from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import check_password_hash
from backend.models import Administrador, Proveedor, Avicultor, Veterinario
import json

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    correo = data.get('correo')
    password = data.get('password')
    tipo = data.get('tipo', 'admin')

    if not correo or not password:
        return jsonify({"mensaje": "Correo y contraseña requeridos"}), 400

    usuario = None
    if tipo == 'admin':
        usuario = Administrador.query.filter_by(correo=correo).first()
    elif tipo == 'proveedor':
        usuario = Proveedor.query.filter_by(correo=correo).first()
    elif tipo == 'veterinario':
        usuario = Veterinario.query.filter_by(correo=correo).first()
    elif tipo == 'avicultor':
        usuario = Avicultor.query.filter_by(correo=correo).first()

    if not usuario or not usuario.password or not check_password_hash(usuario.password, password):
        return jsonify({"mensaje": "Credenciales incorrectas"}), 401

    if hasattr(usuario, 'estado') and usuario.estado != 'activo':
        return jsonify({"mensaje": "Cuenta inactiva"}), 403

    # Identidad enriquecida
    identity = json.dumps({"id": usuario.id, "tipo": tipo})
    
    access_token = create_access_token(
        identity=identity,
        additional_claims={"rol": tipo}
    )

    return jsonify({
        "mensaje": "Login exitoso",
        "token": access_token,
        "usuario": usuario.to_dict(),
        "tipo": tipo
    }), 200

@auth_bp.route('/perfil', methods=['GET'])
@jwt_required()
def obtener_perfil():
    identity_data = json.loads(get_jwt_identity())
    user_id = identity_data['id']
    tipo = identity_data['tipo']
    
    usuario = None
    if tipo == 'admin':
        usuario = Administrador.query.get(user_id)
    elif tipo == 'proveedor':
        usuario = Proveedor.query.get(user_id)
    elif tipo == 'veterinario':
        usuario = Veterinario.query.get(user_id)
    elif tipo == 'avicultor':
        usuario = Avicultor.query.get(user_id)

    if not usuario:
        return jsonify({"mensaje": "Usuario no encontrado"}), 404

    return jsonify({
        "mensaje": "Perfil obtenido",
        "usuario": usuario.to_dict(),
        "tipo": tipo
    }), 200
