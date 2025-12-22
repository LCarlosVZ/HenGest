# CRUD Sistema HENGEST
# Autor: LCarlosVZ
# Tecnologías: Python + Flask + SQLite + JWT

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required, get_jwt_identity
)
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import timedelta
import logging

app = Flask(__name__)
CORS(app)

# ===========================
# CONFIGURACIÓN JWT
# ===========================
app.config['JWT_SECRET_KEY'] = 'hengest_super_secret_key_2024'  # Cambia esto en producción
# ✅ CORRECCIÓN 1: Usar timedelta en lugar de segundos directos
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)  # 1 hora en formato correcto
jwt = JWTManager(app)

# ✅ CORRECCIÓN 2: Activar logging para depuración
logging.basicConfig(level=logging.DEBUG)

# Configuración DB
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///proveedores.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# ===========================
# MODELO PROVEEDOR
# ===========================
class Proveedor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    contacto = db.Column(db.String(100), nullable=False)
    direccion = db.Column(db.String(200), nullable=False)
    calificacion = db.Column(db.Integer, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "contacto": self.contacto,
            "direccion": self.direccion,
            "calificacion": self.calificacion
        }


# ===========================
# CRUD PROVEEDORES (PROTEGIDOS CON JWT)
# ===========================
@app.route('/proveedores', methods=['POST'])
@jwt_required()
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


@app.route('/proveedores', methods=['GET'])
@jwt_required()
def obtener_proveedores():
    proveedores = Proveedor.query.all()
    return jsonify([p.to_dict() for p in proveedores])


@app.route('/proveedores/<int:id>', methods=['GET'])
@jwt_required()
def obtener_proveedor(id):
    proveedor = Proveedor.query.get(id)
    if proveedor:
        return jsonify(proveedor.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


@app.route('/proveedores/<int:id>', methods=['PUT'])
@jwt_required()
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


@app.route('/proveedores/<int:id>', methods=['DELETE'])
@jwt_required()
def eliminar_proveedor(id):
    proveedor = Proveedor.query.get(id)
    if not proveedor:
        return jsonify({"mensaje": "No encontrado"}), 404

    db.session.delete(proveedor)
    db.session.commit()
    return jsonify({"mensaje": "Proveedor eliminado"})


# ===========================
# MODELO AVICULTOR
# ===========================
class Avicultor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    cedula = db.Column(db.String(50), nullable=False)
    telefono = db.Column(db.String(50), nullable=False)
    correo = db.Column(db.String(120), nullable=False)
    lote_asignado = db.Column(db.String(120), nullable=False)
    estado = db.Column(db.String(20), nullable=False)
    experiencia = db.Column(db.String(50), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "cedula": self.cedula,
            "telefono": self.telefono,
            "correo": self.correo,
            "lote_asignado": self.lote_asignado,
            "estado": self.estado,
            "experiencia": self.experiencia
        }


# ===========================
# CRUD AVICULTORES (PROTEGIDOS CON JWT)
# ===========================
@app.route('/avicultores', methods=['POST'])
@jwt_required()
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


@app.route('/avicultores', methods=['GET'])
@jwt_required()
def obtener_avicultores():
    todos = Avicultor.query.all()
    return jsonify([a.to_dict() for a in todos])


@app.route('/avicultores/<int:id>', methods=['GET'])
@jwt_required()
def obtener_avicultor(id):
    avicultor = Avicultor.query.get(id)
    if avicultor:
        return jsonify(avicultor.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


@app.route('/avicultores/<int:id>', methods=['PUT'])
@jwt_required()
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


@app.route('/avicultores/<int:id>', methods=['DELETE'])
@jwt_required()
def eliminar_avicultor(id):
    avicultor = Avicultor.query.get(id)
    if not avicultor:
        return jsonify({"mensaje": "No encontrado"}), 404

    db.session.delete(avicultor)
    db.session.commit()
    return jsonify({"mensaje": "Avicultor eliminado"})


# ===========================
# MODELO VETERINARIO
# ===========================
class Veterinario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    cedula = db.Column(db.String(50), nullable=False)
    telefono = db.Column(db.String(50), nullable=False)
    correo = db.Column(db.String(120), nullable=False)
    especialidad = db.Column(db.String(120), nullable=True)
    estado = db.Column(db.String(20), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "cedula": self.cedula,
            "telefono": self.telefono,
            "correo": self.correo,
            "especialidad": self.especialidad,
            "estado": self.estado
        }


# ===========================
# CRUD VETERINARIOS (PROTEGIDOS CON JWT)
# ===========================
@app.route('/veterinarios', methods=['POST'])
@jwt_required()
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


@app.route('/veterinarios', methods=['GET'])
@jwt_required()
def obtener_veterinarios():
    veterinarios = Veterinario.query.all()
    return jsonify([v.to_dict() for v in veterinarios])


@app.route('/veterinarios/<int:id>', methods=['GET'])
@jwt_required()
def obtener_veterinario(id):
    veterinario = Veterinario.query.get(id)
    if veterinario:
        return jsonify(veterinario.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


@app.route('/veterinarios/<int:id>', methods=['PUT'])
@jwt_required()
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


@app.route('/veterinarios/<int:id>', methods=['DELETE'])
@jwt_required()
def eliminar_veterinario(id):
    veterinario = Veterinario.query.get(id)
    if not veterinario:
        return jsonify({"mensaje": "No encontrado"}), 404

    db.session.delete(veterinario)
    db.session.commit()
    return jsonify({"mensaje": "Veterinario eliminado"})


# ===========================
# MODELO ADMINISTRADOR
# ===========================
class Administrador(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    correo = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(200), nullable=False)
    estado = db.Column(db.String(20), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "correo": self.correo,
            "estado": self.estado
        }


# ===========================
# CRUD ADMINISTRADOR
# ===========================
@app.route('/administradores', methods=['POST'])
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


@app.route('/administradores', methods=['GET'])
@jwt_required()
def obtener_administradores():
    admins = Administrador.query.all()
    return jsonify([a.to_dict() for a in admins])


@app.route('/administradores/<int:id>', methods=['GET'])
@jwt_required()
def obtener_administrador(id):
    admin = Administrador.query.get(id)
    if admin:
        return jsonify(admin.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


# ===========================
# RUTAS DE AUTENTICACIÓN
# ===========================
@app.route('/login', methods=['POST'])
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
    access_token = create_access_token(
        identity=str(admin.id),
        additional_claims={"rol": "admin"}
    )

    return jsonify({
        "mensaje": "Login exitoso",
        "token": access_token,
        "administrador": admin.to_dict()
    }), 200


@app.route('/perfil', methods=['GET'])
@jwt_required()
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
# RUTA PÚBLICA DE VERIFICACIÓN
# ===========================
@app.route('/status', methods=['GET'])
def status():
    return jsonify({
        "mensaje": "API HENGEST funcionando",
        "version": "1.0.0",
        "seguridad": "JWT Activado"
    }), 200


# ===========================
# RUN
# ===========================
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)