# app.py
# CRUD Sistema HENGEST
# Autor: LCarlosVZ
# Tecnologías: Python + Flask + SQLite

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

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
# CRUD PROVEEDORES
# ===========================
@app.route('/proveedores', methods=['POST'])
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
def obtener_proveedores():
    proveedores = Proveedor.query.all()
    return jsonify([p.to_dict() for p in proveedores])


@app.route('/proveedores/<int:id>', methods=['GET'])
def obtener_proveedor(id):
    proveedor = Proveedor.query.get(id)
    if proveedor:
        return jsonify(proveedor.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


@app.route('/proveedores/<int:id>', methods=['PUT'])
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
# CRUD AVICULTORES
# ===========================
@app.route('/avicultores', methods=['POST'])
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
def obtener_avicultores():
    todos = Avicultor.query.all()
    return jsonify([a.to_dict() for a in todos])


@app.route('/avicultores/<int:id>', methods=['GET'])
def obtener_avicultor(id):
    avicultor = Avicultor.query.get(id)
    if avicultor:
        return jsonify(avicultor.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


@app.route('/avicultores/<int:id>', methods=['PUT'])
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
# CRUD VETERINARIOS
# ===========================
@app.route('/veterinarios', methods=['POST'])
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
def obtener_veterinarios():
    veterinarios = Veterinario.query.all()
    return jsonify([v.to_dict() for v in veterinarios])


@app.route('/veterinarios/<int:id>', methods=['GET'])
def obtener_veterinario(id):
    veterinario = Veterinario.query.get(id)
    if veterinario:
        return jsonify(veterinario.to_dict())
    return jsonify({"mensaje": "No encontrado"}), 404


@app.route('/veterinarios/<int:id>', methods=['PUT'])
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
def eliminar_veterinario(id):
    veterinario = Veterinario.query.get(id)
    if not veterinario:
        return jsonify({"mensaje": "No encontrado"}), 404

    db.session.delete(veterinario)
    db.session.commit()
    return jsonify({"mensaje": "Veterinario eliminado"})


# ===========================
# RUN
# ===========================
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
