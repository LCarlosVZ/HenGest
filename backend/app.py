# Sistema HENGEST
# Autor: LCarlosVZ
# Tecnologías: Python + Flask + SQLite + JWT

from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager, jwt_required
from datetime import timedelta
import logging

# Importar modelos y lógica
from models.models_admin import db
from admin_logic import (
    crear_administrador, obtener_administradores, obtener_administrador,
    login, obtener_perfil,
    crear_proveedor, obtener_proveedores, obtener_proveedor,
    actualizar_proveedor, eliminar_proveedor,
    crear_avicultor, obtener_avicultores, obtener_avicultor,
    actualizar_avicultor, eliminar_avicultor,
    crear_veterinario, obtener_veterinarios, obtener_veterinario,
    actualizar_veterinario, eliminar_veterinario
)

app = Flask(__name__)
CORS(app)

# ===========================
# CONFIGURACIÓN JWT
# ===========================
app.config['JWT_SECRET_KEY'] = 'hengest_super_secret_key_2025'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)
jwt = JWTManager(app)

# Activar logging para depuración
logging.basicConfig(level=logging.DEBUG)

# Configuración DB
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///proveedores.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar db con la app
db.init_app(app)

# ===========================
# RUTAS - Solo definen las rutas y decoradores
# ===========================

# CRUD Proveedores
@app.route('/proveedores', methods=['POST'])
@jwt_required()
def crear_proveedor_route():
    return crear_proveedor()

@app.route('/proveedores', methods=['GET'])
@jwt_required()
def obtener_proveedores_route():
    return obtener_proveedores()

@app.route('/proveedores/<int:id>', methods=['GET'])
@jwt_required()
def obtener_proveedor_route(id):
    return obtener_proveedor(id)

@app.route('/proveedores/<int:id>', methods=['PUT'])
@jwt_required()
def actualizar_proveedor_route(id):
    return actualizar_proveedor(id)

@app.route('/proveedores/<int:id>', methods=['DELETE'])
@jwt_required()
def eliminar_proveedor_route(id):
    return eliminar_proveedor(id)

# CRUD Avicultores
@app.route('/avicultores', methods=['POST'])
@jwt_required()
def crear_avicultor_route():
    return crear_avicultor()

@app.route('/avicultores', methods=['GET'])
@jwt_required()
def obtener_avicultores_route():
    return obtener_avicultores()

@app.route('/avicultores/<int:id>', methods=['GET'])
@jwt_required()
def obtener_avicultor_route(id):
    return obtener_avicultor(id)

@app.route('/avicultores/<int:id>', methods=['PUT'])
@jwt_required()
def actualizar_avicultor_route(id):
    return actualizar_avicultor(id)

@app.route('/avicultores/<int:id>', methods=['DELETE'])
@jwt_required()
def eliminar_avicultor_route(id):
    return eliminar_avicultor(id)

# CRUD Veterinarios
@app.route('/veterinarios', methods=['POST'])
@jwt_required()
def crear_veterinario_route():
    return crear_veterinario()

@app.route('/veterinarios', methods=['GET'])
@jwt_required()
def obtener_veterinarios_route():
    return obtener_veterinarios()

@app.route('/veterinarios/<int:id>', methods=['GET'])
@jwt_required()
def obtener_veterinario_route(id):
    return obtener_veterinario(id)

@app.route('/veterinarios/<int:id>', methods=['PUT'])
@jwt_required()
def actualizar_veterinario_route(id):
    return actualizar_veterinario(id)

@app.route('/veterinarios/<int:id>', methods=['DELETE'])
@jwt_required()
def eliminar_veterinario_route(id):
    return eliminar_veterinario(id)

# CRUD Administradores
@app.route('/administradores', methods=['POST'])
def crear_administrador_route():
    return crear_administrador()

@app.route('/administradores', methods=['GET'])
@jwt_required()
def obtener_administradores_route():
    return obtener_administradores()

@app.route('/administradores/<int:id>', methods=['GET'])
@jwt_required()
def obtener_administrador_route(id):
    return obtener_administrador(id)

# Autenticación
@app.route('/login', methods=['POST'])
def login_route():
    return login()

@app.route('/perfil', methods=['GET'])
@jwt_required()
def obtener_perfil_route():
    return obtener_perfil()

# Ruta pública de verificación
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