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
# Cambia el import completo por:
from admin_logic import *

# Nuevos Modelos
from models.alerta import Alerta
from models.actividad import Actividad
from models.configuracion import Configuracion
from models.reporte import Reporte

# Blueprints
from routes.alertas import alertas_bp
from routes.actividad import actividad_bp
from routes.configuracion import configuracion_bp
from routes.reportes import reportes_bp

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
# REGISTRO DE BLUEPRINTS
# ===========================
app.register_blueprint(alertas_bp)
app.register_blueprint(actividad_bp)
app.register_blueprint(configuracion_bp)
app.register_blueprint(reportes_bp)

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
# RUTAS PARA PANEL DE CONTROL ADMINISTRATIVO
# ===========================

# 1. ESTADO DEL SISTEMA - Dashboard
@app.route('/admin/estado', methods=['GET'])
@jwt_required()
def estado_sistema_route():
    from admin_logic import obtener_estado_sistema
    return obtener_estado_sistema()

# 2. CONFIGURACIONES DEL SISTEMA
@app.route('/admin/configuraciones', methods=['GET'])
@jwt_required()
def obtener_configuraciones_route():
    from admin_logic import obtener_configuraciones
    return obtener_configuraciones()

@app.route('/admin/configuraciones/<clave>', methods=['GET'])
@jwt_required()
def obtener_configuracion_route(clave):
    from admin_logic import obtener_configuracion
    return obtener_configuracion(clave)

@app.route('/admin/configuraciones/<clave>', methods=['PUT'])
@jwt_required()
def actualizar_configuracion_route(clave):
    from admin_logic import actualizar_configuracion
    return actualizar_configuracion(clave)

# 3. LOGS Y ACTIVIDAD
@app.route('/admin/logs', methods=['GET'])
@jwt_required()
def obtener_logs_route():
    from admin_logic import obtener_logs
    return obtener_logs()

@app.route('/admin/actividad/reciente', methods=['GET'])
@jwt_required()
def actividad_reciente_route():
    from admin_logic import obtener_actividad_reciente
    return obtener_actividad_reciente()

# 4. ALERTAS AUTOMÁTICAS
@app.route('/admin/alertas', methods=['GET'])
@jwt_required()
def obtener_alertas_route():
    from admin_logic import obtener_alertas
    return obtener_alertas()

@app.route('/admin/alertas/verificar', methods=['POST'])
@jwt_required()
def verificar_inconsistencias_route():
    from admin_logic import verificar_inconsistencias
    return verificar_inconsistencias()

@app.route('/admin/alertas/<int:id>/leida', methods=['PUT'])
@jwt_required()
def marcar_alerta_leida_route(id):
    from admin_logic import marcar_alerta_leida
    return marcar_alerta_leida(id)

@app.route('/admin/alertas/<int:id>/resolver', methods=['PUT'])
@jwt_required()
def resolver_alerta_route(id):
    from admin_logic import resolver_alerta
    return resolver_alerta(id)

# 5. REPORTES Y EXPORTACIÓN
@app.route('/admin/reportes/proveedores', methods=['GET'])
@jwt_required()
def reporte_proveedores_route():
    from admin_logic import generar_reporte_proveedores
    return generar_reporte_proveedores()

@app.route('/admin/reportes/avicultores', methods=['GET'])
@jwt_required()
def reporte_avicultores_route():
    from admin_logic import generar_reporte_avicultores
    return generar_reporte_avicultores()

@app.route('/admin/reportes/veterinarios', methods=['GET'])
@jwt_required()
def reporte_veterinarios_route():
    from admin_logic import generar_reporte_veterinarios
    return generar_reporte_veterinarios()

@app.route('/admin/reportes/alertas', methods=['GET'])
@jwt_required()
def reporte_alertas_route():
    from admin_logic import generar_reporte_alertas
    return generar_reporte_alertas()

# 6. MONITOREO EN TIEMPO REAL
@app.route('/admin/monitoreo', methods=['GET'])
@jwt_required()
def monitoreo_tiempo_real_route():
    from admin_logic import obtener_metricas_tiempo_real
    return obtener_metricas_tiempo_real()

@app.route('/admin/verificacion/manual', methods=['POST'])
@jwt_required()
def verificacion_manual_route():
    from admin_logic import ejecutar_verificacion_manual
    return ejecutar_verificacion_manual()

# ===========================
# RUN
# ===========================
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)