from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from backend.models import db, Producto, Pedido, Proveedor, Avicultor
from datetime import datetime
import json

proveedor_bp = Blueprint('proveedor', __name__)

def check_proveedor():
    """Helper to verify if the user is a provider"""
    identity_data = json.loads(get_jwt_identity())
    if identity_data.get('tipo') != 'proveedor':
        return None
    return identity_data.get('id')

# ===========================
# PRODUCTOS (CRUD)
# ===========================

@proveedor_bp.route('/proveedor/productos', methods=['GET'])
@jwt_required()
def obtener_productos_propios():
    proveedor_id = check_proveedor()
    if not proveedor_id:
        return jsonify({"mensaje": "Solo proveedores pueden ver sus productos"}), 403
    
    productos = Producto.query.filter_by(proveedor_id=proveedor_id).all()
    return jsonify([p.to_dict() for p in productos]), 200

@proveedor_bp.route('/productos', methods=['POST'])
@jwt_required()
def crear_producto():
    proveedor_id = check_proveedor()
    if not proveedor_id:
        return jsonify({"mensaje": "Solo proveedores pueden crear productos"}), 403
    
    data = request.json
    if not data.get('nombre') or not data.get('precio'):
        return jsonify({"mensaje": "Nombre y precio requeridos"}), 400
        
    nuevo = Producto(
        nombre=data['nombre'],
        descripcion=data.get('descripcion'),
        precio=float(data['precio']),
        proveedor_id=proveedor_id
    )
    db.session.add(nuevo)
    db.session.commit()
    
    return jsonify({"mensaje": "Producto creado", "producto": nuevo.to_dict()}), 201

@proveedor_bp.route('/productos/<int:id>', methods=['PUT'])
@jwt_required()
def actualizar_producto(id):
    proveedor_id = check_proveedor()
    if not proveedor_id:
        return jsonify({"mensaje": "No autorizado"}), 403
        
    producto = Producto.query.get(id)
    if not producto:
        return jsonify({"mensaje": "Producto no encontrado"}), 404
        
    if producto.proveedor_id != proveedor_id:
        return jsonify({"mensaje": "No tienes permiso para editar este producto"}), 403
        
    data = request.json
    producto.nombre = data.get('nombre', producto.nombre)
    producto.descripcion = data.get('descripcion', producto.descripcion)
    producto.precio = float(data.get('precio', producto.precio))
    producto.activo = data.get('activo', producto.activo)
    
    db.session.commit()
    return jsonify({"mensaje": "Producto actualizado", "producto": producto.to_dict()}), 200

@proveedor_bp.route('/productos/<int:id>', methods=['DELETE'])
@jwt_required()
def eliminar_producto(id):
    proveedor_id = check_proveedor()
    if not proveedor_id:
        return jsonify({"mensaje": "No autorizado"}), 403
        
    producto = Producto.query.get(id)
    if not producto:
        return jsonify({"mensaje": "Producto no encontrado"}), 404
        
    if producto.proveedor_id != proveedor_id:
        return jsonify({"mensaje": "No tienes permiso para eliminar este producto"}), 403
        
    db.session.delete(producto)
    db.session.commit()
    return jsonify({"mensaje": "Producto eliminado"}), 200

# ===========================
# PEDIDOS (GESTIÓN)
# ===========================

@proveedor_bp.route('/proveedor/pedidos', methods=['GET'])
@jwt_required()
def obtener_pedidos_propios():
    proveedor_id = check_proveedor()
    if not proveedor_id:
        return jsonify({"mensaje": "No autorizado"}), 403
        
    pedidos = Pedido.query.filter_by(proveedor_id=proveedor_id).order_by(Pedido.fecha_creacion.desc()).all()
    return jsonify([p.to_dict() for p in pedidos]), 200

@proveedor_bp.route('/pedidos/<int:id>', methods=['PUT'])
@jwt_required()
def gestionar_pedido(id):
    proveedor_id = check_proveedor()
    if not proveedor_id:
        return jsonify({"mensaje": "No autorizado"}), 403
        
    pedido = Pedido.query.get(id)
    if not pedido:
        return jsonify({"mensaje": "Pedido no encontrado"}), 404
        
    if pedido.proveedor_id != proveedor_id:
        return jsonify({"mensaje": "No tienes permiso sobre este pedido"}), 403
        
    data = request.json
    nuevo_estado = data.get('estado')
    
    if nuevo_estado not in ['aprobado', 'rechazado']:
        return jsonify({"mensaje": "Estado inválido. Use 'aprobado' o 'rechazado'"}), 400
        
    # Lógica de estados controlados
    if pedido.estado != 'pendiente':
        return jsonify({"mensaje": f"No se puede cambiar el estado de un pedido {pedido.estado}"}), 400
        
    pedido.estado = nuevo_estado
    pedido.fecha_actualizacion = datetime.utcnow()
    db.session.commit()
    
    return jsonify({"mensaje": f"Pedido {nuevo_estado} con éxito", "pedido": pedido.to_dict()}), 200

# ===========================
# DASHBOARD PROVEEDOR
# ===========================

@proveedor_bp.route('/proveedor/dashboard', methods=['GET'])
@jwt_required()
def dashboard_proveedor():
    proveedor_id = check_proveedor()
    if not proveedor_id:
        return jsonify({"mensaje": "No autorizado"}), 403
        
    total_productos = Producto.query.filter_by(proveedor_id=proveedor_id).count()
    pedidos_totales = Pedido.query.filter_by(proveedor_id=proveedor_id).count()
    pedidos_pendientes = Pedido.query.filter_by(proveedor_id=proveedor_id, estado='pendiente').count()
    
    # Perfil simplificado para dashboard
    proveedor = Proveedor.query.get(proveedor_id)
    
    return jsonify({
        "productos_count": total_productos,
        "pedidos_count": pedidos_totales,
        "pedidos_pendientes": pedidos_pendientes,
        "proveedor": proveedor.to_dict() if proveedor else None
    }), 200
