# admin_logic.py
# Lógica del administrador para sistema HENGEST
# Autor: LCarlosVZ

from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from models.models_admin import db, Administrador, Proveedor, Avicultor, Veterinario


# ===========================
# CRUD ADMINISTRADOR
# ===========================
def crear_administrador():
    data = request.json

    # Verificar si el correo ya existe
    existe = Administrador.query.filter_by(correo=data['correo']).first()
    if existe:
        return jsonify({"mensaje": "El correo ya está registrado"}), 400

    password_hash = generate_password_hash(data['password'])

    nuevo = Administrador(
        nombre=data['nombre'],
        correo=data['correo'],
        password=password_hash,
        estado=data['estado']
    )

    db.session.add(nuevo)
    db.session.commit()

    return jsonify({
        "mensaje": "Administrador creado",
        "administrador": nuevo.to_dict()
    }), 201


def obtener_administradores():
    admins = Administrador.query.all()
    return jsonify([a.to_dict() for a in admins])


def obtener_administrador(id):
    admin = Administrador.query.get(id)
    if admin:
        return jsonify(admin.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


# ===========================
# AUTENTICACIÓN
# ===========================
def login():
    data = request.json

    # Validar datos requeridos
    if not data.get('correo') or not data.get('password'):
        return jsonify({"mensaje": "Correo y contraseña requeridos"}), 400

    # Buscar administrador
    admin = Administrador.query.filter_by(correo=data['correo']).first()

    if not admin or not check_password_hash(admin.password, data['password']):
        return jsonify({"mensaje": "Credenciales incorrectas"}), 401

    if admin.estado != 'activo':
        return jsonify({"mensaje": "Cuenta inactiva. Contacte al administrador"}), 403

    # ✅ Generar token con claims adicionales
    from flask_jwt_extended import create_access_token
    access_token = create_access_token(
        identity=str(admin.id),
        additional_claims={"rol": "admin"}
    )

    return jsonify({
        "mensaje": "Login exitoso",
        "token": access_token,
        "administrador": admin.to_dict()
    }), 200


def obtener_perfil():
    admin_id = get_jwt_identity()
    admin = Administrador.query.get(admin_id)

    if not admin:
        return jsonify({"mensaje": "Administrador no encontrado"}), 404

    return jsonify({
        "mensaje": "Perfil obtenido",
        "administrador": admin.to_dict()
    }), 200


# ===========================
# CRUD PROVEEDORES
# ===========================
def crear_proveedor():
    data = request.json
    nuevo = Proveedor(
        nombre=data['nombre'],
        contacto=data['contacto'],
        direccion=data['direccion'],
        calificacion=data.get('calificacion')
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "Proveedor creado", "proveedor": nuevo.to_dict()}), 201


def obtener_proveedores():
    proveedores = Proveedor.query.all()
    return jsonify([p.to_dict() for p in proveedores])


def obtener_proveedor(id):
    proveedor = Proveedor.query.get(id)
    if proveedor:
        return jsonify(proveedor.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


def actualizar_proveedor(id):
    proveedor = Proveedor.query.get(id)
    if not proveedor:
        return jsonify({"mensaje": "No encontrado"}), 404

    data = request.json
    proveedor.nombre = data.get('nombre', proveedor.nombre)
    proveedor.contacto = data.get('contacto', proveedor.contacto)
    proveedor.direccion = data.get('direccion', proveedor.direccion)
    proveedor.calificacion = data.get('calificacion', proveedor.calificacion)

    db.session.commit()
    return jsonify({"mensaje": "Proveedor actualizado", "proveedor": proveedor.to_dict()})


def eliminar_proveedor(id):
    proveedor = Proveedor.query.get(id)
    if not proveedor:
        return jsonify({"mensaje": "No encontrado"}), 404

    db.session.delete(proveedor)
    db.session.commit()
    return jsonify({"mensaje": "Proveedor eliminado"})


# ===========================
# CRUD AVICULTORES
# ===========================
def crear_avicultor():
    data = request.json
    nuevo = Avicultor(
        nombre=data['nombre'],
        cedula=data['cedula'],
        telefono=data['telefono'],
        correo=data['correo'],
        lote_asignado=data['lote_asignado'],
        estado=data['estado'],
        experiencia=data.get('experiencia')
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "Avicultor creado", "avicultor": nuevo.to_dict()}), 201


def obtener_avicultores():
    todos = Avicultor.query.all()
    return jsonify([a.to_dict() for a in todos])


def obtener_avicultor(id):
    avicultor = Avicultor.query.get(id)
    if avicultor:
        return jsonify(avicultor.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


def actualizar_avicultor(id):
    avicultor = Avicultor.query.get(id)
    if not avicultor:
        return jsonify({"mensaje": "No encontrado"}), 404

    data = request.json
    avicultor.nombre = data.get('nombre', avicultor.nombre)
    avicultor.cedula = data.get('cedula', avicultor.cedula)
    avicultor.telefono = data.get('telefono', avicultor.telefono)
    avicultor.correo = data.get('correo', avicultor.correo)
    avicultor.lote_asignado = data.get('lote_asignado', avicultor.lote_asignado)
    avicultor.estado = data.get('estado', avicultor.estado)
    avicultor.experiencia = data.get('experiencia', avicultor.experiencia)

    db.session.commit()
    return jsonify({"mensaje": "Avicultor actualizado", "avicultor": avicultor.to_dict()})


def eliminar_avicultor(id):
    avicultor = Avicultor.query.get(id)
    if not avicultor:
        return jsonify({"mensaje": "No encontrado"}), 404

    db.session.delete(avicultor)
    db.session.commit()
    return jsonify({"mensaje": "Avicultor eliminado"})


# ===========================
# CRUD VETERINARIOS
# ===========================
def crear_veterinario():
    data = request.json
    nuevo = Veterinario(
        nombre=data['nombre'],
        cedula=data['cedula'],
        telefono=data['telefono'],
        correo=data['correo'],
        especialidad=data.get('especialidad'),
        estado=data['estado']
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "Veterinario creado", "veterinario": nuevo.to_dict()}), 201


def obtener_veterinarios():
    veterinarios = Veterinario.query.all()
    return jsonify([v.to_dict() for v in veterinarios])


def obtener_veterinario(id):
    veterinario = Veterinario.query.get(id)
    if veterinario:
        return jsonify(veterinario.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


def actualizar_veterinario(id):
    veterinario = Veterinario.query.get(id)
    if not veterinario:
        return jsonify({"mensaje": "No encontrado"}), 404

    data = request.json
    veterinario.nombre = data.get('nombre', veterinario.nombre)
    veterinario.cedula = data.get('cedula', veterinario.cedula)
    veterinario.telefono = data.get('telefono', veterinario.telefono)
    veterinario.correo = data.get('correo', veterinario.correo)
    veterinario.especialidad = data.get('especialidad', veterinario.especialidad)
    veterinario.estado = data.get('estado', veterinario.estado)

    db.session.commit()
    return jsonify({"mensaje": "Veterinario actualizado", "veterinario": veterinario.to_dict()})


def eliminar_veterinario(id):
    veterinario = Veterinario.query.get(id)
    if not veterinario:
        return jsonify({"mensaje": "No encontrado"}), 404

    db.session.delete(veterinario)
    db.session.commit()
    return jsonify({"mensaje": "Veterinario eliminado"})