# Sistema HENGEST
# Autor: LCarlosVZ
# Tecnologías: Python + Flask + SQLite + JWT

from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from datetime import timedelta
import logging
import os

from backend.models import db

# Importar Blueprints
from backend.routes.auth_routes import auth_bp
from backend.routes.admin_routes import admin_bp
from backend.routes.proveedor_routes import proveedor_bp
from backend.routes.alertas import alertas_bp
from backend.routes.actividad import actividad_bp
from backend.routes.configuracion import configuracion_bp
from backend.routes.reportes import reportes_bp

app = Flask(__name__)
CORS(app)

# ===========================
# CONFIGURACIÓN JWT
# ===========================
app.config['JWT_SECRET_KEY'] = 'hengest_super_secret_key_2025'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=12) # Sesión más larga para desarrollo
jwt = JWTManager(app)

# Activar logging para depuración
logging.basicConfig(level=logging.DEBUG)

# Configuración DB - Unificada en la raíz del proyecto
# Usamos una ruta absoluta para que siempre apunte al mismo archivo sin importar desde dónde se ejecute
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
INSTANCE_DIR = os.path.join(ROOT_DIR, 'instance')
if not os.path.exists(INSTANCE_DIR):
    os.makedirs(INSTANCE_DIR)

app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(INSTANCE_DIR, "proveedores.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar db con la app
db.init_app(app)

# ===========================
# REGISTRO DE BLUEPRINTS
# ===========================
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(proveedor_bp)
app.register_blueprint(alertas_bp)
app.register_blueprint(actividad_bp)
app.register_blueprint(configuracion_bp)
app.register_blueprint(reportes_bp)

# Ruta pública de verificación
@app.route('/status', methods=['GET'])
def status():
    return jsonify({
        "mensaje": "API HENGEST funcionando con arquitectura modular",
        "version": "2.0.0",
        "seguridad": "JWT con identidad enriquecida"
    }), 200

# Error 404 global
@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Ruta no encontrada"}), 404

# ===========================
# RUN
# ===========================
if __name__ == '__main__':
    with app.app_context():
        # Crear tablas si no existen (usa migraciones en producción)
        db.create_all()
    app.run(debug=True, port=5000)