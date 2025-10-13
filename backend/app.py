# app.py
# CRUD de Proveedores - Sistema HENGEST
# Autor: LCarlosVZ
# Tecnologías: Python + Flask + SQLite

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Permite peticiones desde React u otros orígenes

# Configuración de la base de datos SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///proveedores.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ===========================
# MODELO DE DATOS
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
# RUTAS CRUD
# ===========================

# Crear un proveedor
@app.route('/proveedores', methods=['POST'])
def crear_proveedor():
    data = request.json
    nuevo = Proveedor(
        nombre=data['nombre'],
        contacto=data['contacto'],
        direccion=data['direccion'],
        calificacion=data.get('calificacion', None)
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "Proveedor creado correctamente", "proveedor": nuevo.to_dict()}), 201

# Obtener todos los proveedores
@app.route('/proveedores', methods=['GET'])
def obtener_proveedores():
    proveedores = Proveedor.query.all()
    return jsonify([p.to_dict() for p in proveedores])

# Obtener un proveedor por ID
@app.route('/proveedores/<int:id>', methods=['GET'])
def obtener_proveedor(id):
    proveedor = Proveedor.query.get(id)
    if proveedor:
        return jsonify(proveedor.to_dict())
    return jsonify({"mensaje": "Proveedor no encontrado"}), 404

# Actualizar proveedor
@app.route('/proveedores/<int:id>', methods=['PUT'])
def actualizar_proveedor(id):
    proveedor = Proveedor.query.get(id)
    if not proveedor:
        return jsonify({"mensaje": "Proveedor no encontrado"}), 404

    data = request.json
    proveedor.nombre = data.get('nombre', proveedor.nombre)
    proveedor.contacto = data.get('contacto', proveedor.contacto)
    proveedor.direccion = data.get('direccion', proveedor.direccion)
    proveedor.calificacion = data.get('calificacion', proveedor.calificacion)
    db.session.commit()
    return jsonify({"mensaje": "Proveedor actualizado correctamente", "proveedor": proveedor.to_dict()})

# Eliminar proveedor
@app.route('/proveedores/<int:id>', methods=['DELETE'])
def eliminar_proveedor(id):
    proveedor = Proveedor.query.get(id)
    if not proveedor:
        return jsonify({"mensaje": "Proveedor no encontrado"}), 404
    db.session.delete(proveedor)
    db.session.commit()
    return jsonify({"mensaje": "Proveedor eliminado correctamente"})

# ===========================
# INICIALIZAR BASE DE DATOS
# ===========================
@app.before_first_request
def crear_tablas():
    db.create_all()

# ===========================
# EJECUCIÓN DEL SERVIDOR
# ===========================
if __name__ == '__main__':
    app.run(debug=True)

