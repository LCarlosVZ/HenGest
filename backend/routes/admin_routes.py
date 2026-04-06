from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
import json
from backend.admin_logic import (
    crear_proveedor, obtener_proveedores, obtener_proveedor, actualizar_proveedor, eliminar_proveedor,
    crear_avicultor, obtener_avicultores, obtener_avicultor, actualizar_avicultor, eliminar_avicultor,
    crear_veterinario, obtener_veterinarios, obtener_veterinario, actualizar_veterinario, eliminar_veterinario,
    crear_administrador, obtener_administradores, obtener_administrador,
    obtener_estado_sistema, obtener_configuraciones, obtener_configuracion, actualizar_configuracion,
    obtener_logs, obtener_actividad_reciente, obtener_alertas, verificar_inconsistencias,
    marcar_alerta_leida, resolver_alerta, generar_reporte_proveedores,
    generar_reporte_avicultores, generar_reporte_veterinarios, generar_reporte_alertas,
    obtener_metricas_tiempo_real, ejecutar_verificacion_manual
)

admin_bp = Blueprint('admin', __name__)

def check_admin():
    """Helper to verify if the user is an admin"""
    identity_data = json.loads(get_jwt_identity())
    if identity_data.get('tipo') != 'admin':
        return False
    return True

# ===========================
# CRUD PROVEEDORES
# ===========================
@admin_bp.route('/proveedores', methods=['POST'])
@jwt_required()
def route_crear_proveedor():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return crear_proveedor()

@admin_bp.route('/proveedores', methods=['GET'])
@jwt_required()
def route_obtener_proveedores():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_proveedores()

@admin_bp.route('/proveedores/<int:id>', methods=['GET'])
@jwt_required()
def route_obtener_proveedor(id):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_proveedor(id)

@admin_bp.route('/proveedores/<int:id>', methods=['PUT'])
@jwt_required()
def route_actualizar_proveedor(id):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return actualizar_proveedor(id)

@admin_bp.route('/proveedores/<int:id>', methods=['DELETE'])
@jwt_required()
def route_eliminar_proveedor(id):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return eliminar_proveedor(id)

# ===========================
# CRUD AVICULTORES
# ===========================
@admin_bp.route('/avicultores', methods=['POST'])
@jwt_required()
def route_crear_avicultor():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return crear_avicultor()

@admin_bp.route('/avicultores', methods=['GET'])
@jwt_required()
def route_obtener_avicultores():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_avicultores()

@admin_bp.route('/avicultores/<int:id>', methods=['GET'])
@jwt_required()
def route_obtener_avicultor(id):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_avicultor(id)

@admin_bp.route('/avicultores/<int:id>', methods=['PUT'])
@jwt_required()
def route_actualizar_avicultor(id):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return actualizar_avicultor(id)

@admin_bp.route('/avicultores/<int:id>', methods=['DELETE'])
@jwt_required()
def route_eliminar_avicultor(id):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return eliminar_avicultor(id)

# ===========================
# CRUD VETERINARIOS
# ===========================
@admin_bp.route('/veterinarios', methods=['POST'])
@jwt_required()
def route_crear_veterinario():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return crear_veterinario()

@admin_bp.route('/veterinarios', methods=['GET'])
@jwt_required()
def route_obtener_veterinarios():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_veterinarios()

@admin_bp.route('/veterinarios/<int:id>', methods=['GET'])
@jwt_required()
def route_obtener_veterinario(id):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_veterinario(id)

@admin_bp.route('/veterinarios/<int:id>', methods=['PUT'])
@jwt_required()
def route_actualizar_veterinario(id):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return actualizar_veterinario(id)

@admin_bp.route('/veterinarios/<int:id>', methods=['DELETE'])
@jwt_required()
def route_eliminar_veterinario(id):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return eliminar_veterinario(id)

# ===========================
# ESTADO Y MONITOREO
# ===========================
@admin_bp.route('/admin/estado', methods=['GET'])
@jwt_required()
def route_obtener_estado_sistema():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_estado_sistema()

@admin_bp.route('/admin/logs', methods=['GET'])
@jwt_required()
def route_obtener_logs():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_logs()

@admin_bp.route('/admin/actividad/reciente', methods=['GET'])
@jwt_required()
def route_actividad_reciente():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_actividad_reciente()

@admin_bp.route('/admin/alertas', methods=['GET'])
@jwt_required()
def route_obtener_alertas():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_alertas()

@admin_bp.route('/admin/alertas/verificar', methods=['POST'])
@jwt_required()
def route_verificar_inconsistencias():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return verificar_inconsistencias()

# ===========================
# CONFIGURACIONES
# ===========================
@admin_bp.route('/admin/configuraciones', methods=['GET'])
@jwt_required()
def route_obtener_configuraciones():
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_configuraciones()

@admin_bp.route('/admin/configuraciones/<clave>', methods=['GET'])
@jwt_required()
def route_obtener_configuracion(clave):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return obtener_configuracion(clave)

@admin_bp.route('/admin/configuraciones/<clave>', methods=['PUT'])
@jwt_required()
def route_actualizar_configuracion(clave):
    if not check_admin(): return jsonify({"mensaje": "Acceso denegado"}), 403
    return actualizar_configuracion(clave)
