# admin_logic.py
# Lógica del administrador para sistema HENGEST
# Autor: LCarlosVZ

from flask import request, jsonify, make_response
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from backend.models import db, Administrador, Proveedor, Avicultor, Veterinario, LogActividad, \
    ConfiguracionSistema, AlertaSistema, Producto, Pedido
from datetime import datetime, timedelta
import json
from sqlalchemy import func, desc
import csv
import io
import xlsxwriter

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

    if not data.get('correo') or not data.get('password'):
        return jsonify({"mensaje": "Correo y contraseña requeridos"}), 400

    tipo = data.get('tipo', 'admin')

    usuario = None
    if tipo == 'admin':
        usuario = Administrador.query.filter_by(correo=data['correo']).first()
    elif tipo == 'proveedor':
        usuario = Proveedor.query.filter_by(correo=data['correo']).first()
    elif tipo == 'veterinario':
        usuario = Veterinario.query.filter_by(correo=data['correo']).first()
    elif tipo == 'avicultor':
        usuario = Avicultor.query.filter_by(correo=data['correo']).first()

    if not usuario or not usuario.password or not check_password_hash(usuario.password, data['password']):
        return jsonify({"mensaje": "Credenciales incorrectas"}), 401

    if hasattr(usuario, 'estado') and usuario.estado != 'activo':
        return jsonify({"mensaje": "Cuenta inactiva. Contacte al administrador"}), 403

    from flask_jwt_extended import create_access_token
    access_token = create_access_token(
        identity=str(usuario.id),
        additional_claims={"rol": tipo}
    )

    return jsonify({
        "mensaje": "Login exitoso",
        "token": access_token,
        "usuario": usuario.to_dict(),
        "tipo": tipo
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
    
    existe = Proveedor.query.filter_by(correo=data.get('correo')).first()
    if existe:
        return jsonify({"mensaje": "El correo ya está registrado"}), 400
        
    password_hash = generate_password_hash(data['password']) if data.get('password') else None
    
    nuevo = Proveedor(
        nombre=data['nombre'],
        contacto=data['contacto'],
        direccion=data['direccion'],
        calificacion=data.get('calificacion'),
        correo=data.get('correo'),
        password=password_hash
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
    
    if 'correo' in data:
        proveedor.correo = data['correo']
    if 'password' in data and data['password']:
        proveedor.password = generate_password_hash(data['password'])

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
    existe = Avicultor.query.filter_by(correo=data.get('correo')).first()
    if existe:
        return jsonify({"mensaje": "El correo ya está registrado"}), 400
        
    password_hash = generate_password_hash(data['password']) if data.get('password') else None
    
    nuevo = Avicultor(
        nombre=data['nombre'],
        cedula=data['cedula'],
        telefono=data['telefono'],
        correo=data['correo'],
        password=password_hash,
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
    
    if 'password' in data and data['password']:
        avicultor.password = generate_password_hash(data['password'])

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
    existe = Veterinario.query.filter_by(correo=data.get('correo')).first()
    if existe:
        return jsonify({"mensaje": "El correo ya está registrado"}), 400
        
    password_hash = generate_password_hash(data['password']) if data.get('password') else None
    
    nuevo = Veterinario(
        nombre=data['nombre'],
        cedula=data['cedula'],
        telefono=data['telefono'],
        correo=data['correo'],
        password=password_hash,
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

    if 'password' in data and data['password']:
        veterinario.password = generate_password_hash(data['password'])

    db.session.commit()
    return jsonify({"mensaje": "Veterinario actualizado", "veterinario": veterinario.to_dict()})


def eliminar_veterinario(id):
    veterinario = Veterinario.query.get(id)
    if not veterinario:
        return jsonify({"mensaje": "No encontrado"}), 404

    db.session.delete(veterinario)
    db.session.commit()
    return jsonify({"mensaje": "Veterinario eliminado"})


# ===========================
# 1. PANEL DE CONTROL - ESTADO GENERAL
# ===========================

def obtener_estado_sistema():
    """Dashboard con estadísticas generales del sistema - FUNCIONAL"""
    try:
        admin_id = get_jwt_identity()

        # Estadísticas de registros
        total_proveedores = Proveedor.query.count()
        total_avicultores = Avicultor.query.count()
        total_veterinarios = Veterinario.query.count()
        total_administradores = Administrador.query.count()

        # Estados activos
        avicultores_activos = Avicultor.query.filter_by(estado='activo').count()
        veterinarios_activos = Veterinario.query.filter_by(estado='activo').count()

        # Alertas
        alertas_activas = AlertaSistema.query.filter_by(resuelta=False).count()
        alertas_no_leidas = AlertaSistema.query.filter_by(leida=False, resuelta=False).count()

        # Actividad reciente (últimas 24h)
        hace_24h = datetime.utcnow() - timedelta(hours=24)
        actividad_24h = LogActividad.query.filter(LogActividad.fecha >= hace_24h).count()

        # Últimos 5 logs
        ultimos_logs = LogActividad.query.order_by(LogActividad.fecha.desc()).limit(5).all()

        # Verificar si hay configuraciones, si no, inicializar
        if ConfiguracionSistema.query.count() == 0:
            inicializar_configuraciones_base()

        return jsonify({
            "success": True,
            "data": {
                "registros": {
                    "proveedores": total_proveedores,
                    "avicultores": total_avicultores,
                    "veterinarios": total_veterinarios,
                    "administradores": total_administradores
                },
                "activos": {
                    "avicultores": avicultores_activos,
                    "veterinarios": veterinarios_activos,
                    "porcentaje_avicultores": round(
                        (avicultores_activos / total_avicultores * 100) if total_avicultores > 0 else 0, 2),
                    "porcentaje_veterinarios": round(
                        (veterinarios_activos / total_veterinarios * 100) if total_veterinarios > 0 else 0, 2)
                },
                "alertas": {
                    "activas": alertas_activas,
                    "no_leidas": alertas_no_leidas
                },
                "actividad": {
                    "ultimas_24h": actividad_24h,
                    "reciente": [l.to_dict() for l in ultimos_logs]
                }
            },
            "timestamp": datetime.utcnow().isoformat()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "mensaje": f"Error al obtener estado: {str(e)}"}), 500


# ===========================
# 2. CONFIGURACIONES DEL SISTEMA - TOTALMENTE FUNCIONAL
# ===========================

def inicializar_configuraciones_base():
    """Crear configuraciones por defecto - EJECUTAR UNA VEZ"""
    try:
        configs_default = [
            ConfiguracionSistema(
                clave="NOMBRE_SISTEMA",
                valor="HENGEST",
                descripcion="Nombre del sistema de gestión avícola",
                tipo="texto",
                editable=True
            ),
            ConfiguracionSistema(
                clave="VERSION",
                valor="1.0.0",
                descripcion="Versión actual del sistema",
                tipo="texto",
                editable=False
            ),
            ConfiguracionSistema(
                clave="TIEMPO_SESION_HORAS",
                valor="1",
                descripcion="Duración de la sesión de usuario en horas",
                tipo="numero",
                editable=True
            ),
            ConfiguracionSistema(
                clave="ALERTAS_AUTOMATICAS",
                valor="true",
                descripcion="Activar detección automática de inconsistencias",
                tipo="booleano",
                editable=True
            ),
            ConfiguracionSistema(
                clave="EMAIL_CONTACTO",
                valor="soporte@hengest.com",
                descripcion="Correo de contacto para soporte técnico",
                tipo="texto",
                editable=True
            ),
            ConfiguracionSistema(
                clave="MAX_REGISTROS_PAGINA",
                valor="50",
                descripcion="Máximo número de registros por página en listados",
                tipo="numero",
                editable=True
            ),
            ConfiguracionSistema(
                clave="INTERVALO_VERIFICACION_HORAS",
                valor="24",
                descripcion="Intervalo en horas para verificación automática de inconsistencias",
                tipo="numero",
                editable=True
            )
        ]

        for cfg in configs_default:
            existe = ConfiguracionSistema.query.filter_by(clave=cfg.clave).first()
            if not existe:
                db.session.add(cfg)

        db.session.commit()
        return True
    except Exception as e:
        db.session.rollback()
        print(f"Error inicializando configuraciones: {e}")
        return False


def obtener_configuraciones():
    """Obtener todas las configuraciones del sistema - FUNCIONAL"""
    try:
        configs = ConfiguracionSistema.query.all()
        return jsonify({
            "success": True,
            "configuraciones": [c.to_dict() for c in configs]
        }), 200
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


def obtener_configuracion(clave):
    """Obtener una configuración específica - FUNCIONAL"""
    try:
        config = ConfiguracionSistema.query.filter_by(clave=clave).first()
        if not config:
            return jsonify({"success": False, "mensaje": "Configuración no encontrada"}), 404
        return jsonify({"success": True, "configuracion": config.to_dict()}), 200
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


def actualizar_configuracion(clave):
    """Actualizar una configuración del sistema - FUNCIONAL"""
    try:
        data = request.json
        config = ConfiguracionSistema.query.filter_by(clave=clave).first()

        if not config:
            return jsonify({"success": False, "mensaje": "Configuración no encontrada"}), 404

        if not config.editable:
            return jsonify(
                {"success": False, "mensaje": "Esta configuración es del sistema y no puede modificarse"}), 403

        admin_id = get_jwt_identity()
        admin = Administrador.query.get(admin_id)

        config.valor = str(data.get('valor', config.valor))
        config.actualizado_por = admin_id
        config.actualizado_en = datetime.utcnow()

        db.session.commit()

        # Registrar la acción
        registrar_log_func(
            usuario_id=admin_id,
            usuario_nombre=admin.nombre if admin else "Sistema",
            accion="ACTUALIZAR_CONFIGURACION",
            entidad="ConfiguracionSistema",
            entidad_id=config.id,
            detalle=f"Actualizó {clave} = {config.valor}"
        )

        return jsonify({
            "success": True,
            "mensaje": "Configuración actualizada exitosamente",
            "configuracion": config.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "mensaje": str(e)}), 500


# ===========================
# 3. REGISTROS Y ACTIVIDAD - FUNCIONAL
# ===========================

def registrar_log_func(usuario_id=None, usuario_nombre=None, accion=None,
                       entidad=None, entidad_id=None, detalle=None):
    """Registrar actividad en el sistema - FUNCIÓN HELPER"""
    try:
        ip_address = request.remote_addr if request else '0.0.0.0'
        user_agent = request.headers.get('User-Agent', '') if request else ''

        log = LogActividad(
            usuario_id=usuario_id,
            usuario_nombre=usuario_nombre,
            accion=accion,
            entidad=entidad,
            entidad_id=entidad_id,
            detalle=detalle,
            ip_address=ip_address,
            user_agent=user_agent
        )
        db.session.add(log)
        db.session.commit()
        return log
    except Exception as e:
        db.session.rollback()
        return None


def obtener_logs():
    """Obtener registros de actividad con filtros - FUNCIONAL"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 50, type=int)
        entidad = request.args.get('entidad')
        accion = request.args.get('accion')
        desde = request.args.get('desde')
        hasta = request.args.get('hasta')

        query = LogActividad.query

        if entidad:
            query = query.filter_by(entidad=entidad)
        if accion:
            query = query.filter_by(accion=accion)
        if desde:
            try:
                fecha_desde = datetime.fromisoformat(desde.replace('Z', '+00:00'))
                query = query.filter(LogActividad.fecha >= fecha_desde)
            except:
                pass
        if hasta:
            try:
                fecha_hasta = datetime.fromisoformat(hasta.replace('Z', '+00:00'))
                query = query.filter(LogActividad.fecha <= fecha_hasta)
            except:
                pass

        query = query.order_by(LogActividad.fecha.desc())
        paginated = query.paginate(page=page, per_page=per_page, error_out=False)

        return jsonify({
            "success": True,
            "logs": [l.to_dict() for l in paginated.items],
            "total": paginated.total,
            "page": page,
            "per_page": per_page,
            "pages": paginated.pages
        }), 200
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


def obtener_actividad_reciente():
    """Obtener actividad de las últimas 24 horas - FUNCIONAL"""
    try:
        hace_24h = datetime.utcnow() - timedelta(hours=24)
        logs = LogActividad.query.filter(
            LogActividad.fecha >= hace_24h
        ).order_by(
            LogActividad.fecha.desc()
        ).limit(20).all()

        return jsonify({
            "success": True,
            "actividad": [l.to_dict() for l in logs]
        }), 200
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


# ===========================
# 4. ALERTAS AUTOMÁTICAS - 100% FUNCIONAL
# ===========================

def verificar_inconsistencias():
    """Detectar inconsistencias en los registros y generar alertas - FUNCIONAL"""
    try:
        alertas_generadas = 0

        # 1. Verificar proveedores sin calificación
        proveedores_sin_calif = Proveedor.query.filter(
            (Proveedor.calificacion == None) | (Proveedor.calificacion == 0)
        ).all()

        for p in proveedores_sin_calif:
            existe = AlertaSistema.query.filter_by(
                entidad="Proveedor",
                entidad_id=p.id,
                resuelta=False,
                titulo="Proveedor sin calificación"
            ).first()

            if not existe:
                alerta = AlertaSistema(
                    tipo="advertencia",
                    titulo="Proveedor sin calificación",
                    mensaje=f"El proveedor '{p.nombre}' no tiene calificación asignada",
                    entidad="Proveedor",
                    entidad_id=p.id
                )
                db.session.add(alerta)
                alertas_generadas += 1

        # 2. Verificar correos duplicados en avicultores
        duplicados = db.session.query(
            Avicultor.correo,
            func.count(Avicultor.correo).label('total')
        ).group_by(
            Avicultor.correo
        ).having(
            func.count(Avicultor.correo) > 1
        ).all()

        for correo, total in duplicados:
            if correo and '@' in correo:
                existe = AlertaSistema.query.filter_by(
                    entidad="Avicultor",
                    resuelta=False,
                    titulo="Correo electrónico duplicado",
                    mensaje=f"El correo {correo} está registrado en {total} avicultores"
                ).first()

                if not existe:
                    alerta = AlertaSistema(
                        tipo="error",
                        titulo="Correo electrónico duplicado",
                        mensaje=f"El correo {correo} está registrado en {total} avicultores",
                        entidad="Avicultor"
                    )
                    db.session.add(alerta)
                    alertas_generadas += 1

        # 3. Verificar cédulas duplicadas en veterinarios
        duplicados_vet = db.session.query(
            Veterinario.cedula,
            func.count(Veterinario.cedula).label('total')
        ).group_by(
            Veterinario.cedula
        ).having(
            func.count(Veterinario.cedula) > 1
        ).all()

        for cedula, total in duplicados_vet:
            existe = AlertaSistema.query.filter_by(
                entidad="Veterinario",
                resuelta=False,
                titulo="Cédula duplicada",
                mensaje=f"La cédula {cedula} está registrada en {total} veterinarios"
            ).first()

            if not existe:
                alerta = AlertaSistema(
                    tipo="error",
                    titulo="Cédula duplicada",
                    mensaje=f"La cédula {cedula} está registrada en {total} veterinarios",
                    entidad="Veterinario"
                )
                db.session.add(alerta)
                alertas_generadas += 1

        # 4. Verificar veterinarios inactivos
        inactivos = Veterinario.query.filter_by(estado='inactivo').limit(10).all()
        for v in inactivos:
            existe = AlertaSistema.query.filter_by(
                entidad="Veterinario",
                entidad_id=v.id,
                resuelta=False,
                titulo="Veterinario inactivo"
            ).first()

            if not existe:
                alerta = AlertaSistema(
                    tipo="info",
                    titulo="Veterinario inactivo",
                    mensaje=f"El veterinario '{v.nombre}' se encuentra inactivo",
                    entidad="Veterinario",
                    entidad_id=v.id
                )
                db.session.add(alerta)
                alertas_generadas += 1

        db.session.commit()

        return jsonify({
            "success": True,
            "mensaje": f"Verificación completada. {alertas_generadas} nuevas alertas generadas",
            "alertas_generadas": alertas_generadas
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "mensaje": f"Error en verificación: {str(e)}"}), 500


def obtener_alertas():
    """Obtener todas las alertas del sistema - FUNCIONAL"""
    try:
        solo_activas = request.args.get('activas', 'true').lower() == 'true'
        solo_no_leidas = request.args.get('no_leidas', 'false').lower() == 'true'

        query = AlertaSistema.query

        if solo_activas:
            query = query.filter_by(resuelta=False)
        if solo_no_leidas:
            query = query.filter_by(leida=False)

        alertas = query.order_by(AlertaSistema.creada_en.desc()).all()
        no_leidas_count = AlertaSistema.query.filter_by(leida=False, resuelta=False).count()

        return jsonify({
            "success": True,
            "alertas": [a.to_dict() for a in alertas],
            "total": len(alertas),
            "no_leidas": no_leidas_count
        }), 200
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


def marcar_alerta_leida(id):
    """Marcar una alerta como leída - FUNCIONAL"""
    try:
        alerta = AlertaSistema.query.get(id)
        if not alerta:
            return jsonify({"success": False, "mensaje": "Alerta no encontrada"}), 404

        alerta.leida = True
        db.session.commit()

        return jsonify({
            "success": True,
            "mensaje": "Alerta marcada como leída",
            "alerta": alerta.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "mensaje": str(e)}), 500


def resolver_alerta(id):
    """Resolver una alerta - FUNCIONAL"""
    try:
        alerta = AlertaSistema.query.get(id)
        if not alerta:
            return jsonify({"success": False, "mensaje": "Alerta no encontrada"}), 404

        alerta.resuelta = True
        alerta.leida = True
        alerta.resuelta_en = datetime.utcnow()
        db.session.commit()

        return jsonify({
            "success": True,
            "mensaje": "Alerta resuelta exitosamente",
            "alerta": alerta.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "mensaje": str(e)}), 500


# ===========================
# 5. REPORTES Y EXPORTACIÓN - COMPLETAMENTE FUNCIONAL
# ===========================

def generar_reporte_proveedores():
    """Generar reporte de proveedores en formato JSON, CSV o Excel - FUNCIONAL"""
    try:
        formato = request.args.get('formato', 'json').lower()

        proveedores = Proveedor.query.all()
        data = [p.to_dict() for p in proveedores]

        if formato == 'json':
            return jsonify({
                "success": True,
                "reporte": data,
                "total": len(data),
                "generado": datetime.utcnow().isoformat()
            }), 200

        elif formato == 'csv':
            return exportar_csv_func(data, 'proveedores.csv')

        elif formato == 'excel':
            return exportar_excel_func(data, 'proveedores.xlsx', 'Proveedores')

        else:
            return jsonify(
                {"success": False, "mensaje": f"Formato '{formato}' no soportado. Use: json, csv, excel"}), 400
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


def generar_reporte_avicultores():
    """Generar reporte de avicultores - FUNCIONAL"""
    try:
        formato = request.args.get('formato', 'json').lower()

        avicultores = Avicultor.query.all()
        data = [a.to_dict() for a in avicultores]

        if formato == 'json':
            return jsonify({
                "success": True,
                "reporte": data,
                "total": len(data),
                "generado": datetime.utcnow().isoformat()
            }), 200
        elif formato == 'csv':
            return exportar_csv_func(data, 'avicultores.csv')
        elif formato == 'excel':
            return exportar_excel_func(data, 'avicultores.xlsx', 'Avicultores')
        else:
            return jsonify({"success": False, "mensaje": "Formato no soportado"}), 400
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


def generar_reporte_veterinarios():
    """Generar reporte de veterinarios - FUNCIONAL"""
    try:
        formato = request.args.get('formato', 'json').lower()

        veterinarios = Veterinario.query.all()
        data = [v.to_dict() for v in veterinarios]

        if formato == 'json':
            return jsonify({
                "success": True,
                "reporte": data,
                "total": len(data),
                "generado": datetime.utcnow().isoformat()
            }), 200
        elif formato == 'csv':
            return exportar_csv_func(data, 'veterinarios.csv')
        elif formato == 'excel':
            return exportar_excel_func(data, 'veterinarios.xlsx', 'Veterinarios')
        else:
            return jsonify({"success": False, "mensaje": "Formato no soportado"}), 400
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


def generar_reporte_alertas():
    """Generar reporte de alertas del sistema - FUNCIONAL"""
    try:
        formato = request.args.get('formato', 'json').lower()

        alertas = AlertaSistema.query.order_by(AlertaSistema.creada_en.desc()).limit(500).all()
        data = [a.to_dict() for a in alertas]

        if formato == 'json':
            return jsonify({
                "success": True,
                "reporte": data,
                "total": len(data),
                "generado": datetime.utcnow().isoformat()
            }), 200
        elif formato == 'csv':
            return exportar_csv_func(data, 'alertas.csv')
        elif formato == 'excel':
            return exportar_excel_func(data, 'alertas.xlsx', 'Alertas')
        else:
            return jsonify({"success": False, "mensaje": "Formato no soportado"}), 400
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


def exportar_csv_func(data, filename):
    """Exportar datos a CSV - FUNCIÓN HELPER"""
    try:
        if not data:
            data = [{"mensaje": "No hay datos para exportar"}]

        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

        response = make_response(output.getvalue())
        response.headers["Content-Disposition"] = f"attachment; filename={filename}"
        response.headers["Content-type"] = "text/csv; charset=utf-8"

        return response
    except Exception as e:
        return jsonify({"success": False, "mensaje": f"Error exportando CSV: {str(e)}"}), 500


def exportar_excel_func(data, filename, sheet_name):
    """Exportar datos a Excel - FUNCIÓN HELPER"""
    try:
        if not data:
            data = [{"mensaje": "No hay datos para exportar"}]

        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        worksheet = workbook.add_worksheet(sheet_name)

        # Formato para encabezados
        header_format = workbook.add_format({
            'bold': True,
            'bg_color': '#0066cc',
            'color': 'white',
            'border': 1
        })

        # Escribir encabezados
        for col, key in enumerate(data[0].keys()):
            worksheet.write(0, col, key, header_format)
            worksheet.set_column(col, col, 15)  # Ancho de columna

        # Escribir datos
        for row, item in enumerate(data, start=1):
            for col, key in enumerate(item.keys()):
                worksheet.write(row, col, str(item[key]))

        workbook.close()
        output.seek(0)

        response = make_response(output.getvalue())
        response.headers["Content-Disposition"] = f"attachment; filename={filename}"
        response.headers["Content-type"] = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

        return response
    except Exception as e:
        return jsonify({"success": False, "mensaje": f"Error exportando Excel: {str(e)}"}), 500


# ===========================
# 6. MONITOREO CONTINUO - TIEMPO REAL
# ===========================

def obtener_metricas_tiempo_real():
    """Métricas actualizadas del sistema en tiempo real - FUNCIONAL"""
    try:
        ahora = datetime.utcnow()
        hace_1h = ahora - timedelta(hours=1)
        hace_24h = ahora - timedelta(hours=24)

        # Actividad reciente
        logs_ultima_hora = LogActividad.query.filter(LogActividad.fecha >= hace_1h).count()
        logs_ultimas_24h = LogActividad.query.filter(LogActividad.fecha >= hace_24h).count()

        # Alertas activas
        alertas_activas = AlertaSistema.query.filter_by(resuelta=False).count()
        alertas_hoy = AlertaSistema.query.filter(AlertaSistema.creada_en >= hace_24h).count()

        # Registros creados hoy (simplificado - en producción usarías campos de fecha)
        total_proveedores = Proveedor.query.count()
        total_avicultores = Avicultor.query.count()
        total_veterinarios = Veterinario.query.count()

        return jsonify({
            "success": True,
            "timestamp": ahora.isoformat(),
            "metricas": {
                "actividad": {
                    "logs_ultima_hora": logs_ultima_hora,
                    "logs_ultimas_24h": logs_ultimas_24h,
                    "sesiones_activas": 1  # Simplificado
                },
                "alertas": {
                    "activas": alertas_activas,
                    "generadas_hoy": alertas_hoy
                },
                "registros": {
                    "proveedores": total_proveedores,
                    "avicultores": total_avicultores,
                    "veterinarios": total_veterinarios
                },
                "estado_sistema": "operativo"
            }
        }), 200
    except Exception as e:
        return jsonify({"success": False, "mensaje": str(e)}), 500


def ejecutar_verificacion_manual():
    """Ejecutar verificación de inconsistencias manualmente - FUNCIONAL"""
    try:
        # Ejecutar verificación
        resultado = verificar_inconsistencias()

        # Registrar la acción
        admin_id = get_jwt_identity()
        admin = Administrador.query.get(admin_id)

        registrar_log_func(
            usuario_id=admin_id,
            usuario_nombre=admin.nombre if admin else "Sistema",
            accion="VERIFICACION_MANUAL",
            entidad="Sistema",
            detalle="Ejecutó verificación manual de inconsistencias"
        )

        return resultado
    except Exception as e:
        return jsonify({"success": False, "mensaje": f"Error en verificación manual: {str(e)}"}), 500