# models.py
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import json
from sqlalchemy import func, and_, or_, not_, desc
import csv
import io
import xlsxwriter
from flask import send_file, make_response
import hashlib

db = SQLAlchemy()

class Proveedor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    contacto = db.Column(db.String(100), nullable=False)
    direccion = db.Column(db.String(200), nullable=False)
    calificacion = db.Column(db.Integer, nullable=True)
    correo = db.Column(db.String(120), unique=True, nullable=True)
    password = db.Column(db.String(200), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "contacto": self.contacto,
            "direccion": self.direccion,
            "calificacion": self.calificacion,
            "correo": self.correo
        }


class Avicultor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    cedula = db.Column(db.String(50), nullable=False)
    telefono = db.Column(db.String(50), nullable=False)
    correo = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(200), nullable=True)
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


class Veterinario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    cedula = db.Column(db.String(50), nullable=False)
    telefono = db.Column(db.String(50), nullable=False)
    correo = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(200), nullable=True)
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


class ConfiguracionSistema(db.Model):
    """Parámetros configurables del sistema"""
    __tablename__ = 'configuracion_sistema'
    id = db.Column(db.Integer, primary_key=True)
    clave = db.Column(db.String(100), nullable=False, unique=True)
    valor = db.Column(db.String(500), nullable=False)
    descripcion = db.Column(db.String(200))
    tipo = db.Column(db.String(50), default='texto')
    editable = db.Column(db.Boolean, default=True)
    actualizado_por = db.Column(db.Integer, db.ForeignKey('administrador.id'))
    actualizado_en = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "clave": self.clave,
            "valor": self.valor,
            "descripcion": self.descripcion,
            "tipo": self.tipo,
            "editable": self.editable,
            "actualizado_en": self.actualizado_en.isoformat() if self.actualizado_en else None
        }


class LogActividad(db.Model):
    """Registro de actividad del sistema"""
    __tablename__ = 'log_actividad'
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('administrador.id'), nullable=True)
    usuario_nombre = db.Column(db.String(120))
    accion = db.Column(db.String(100), nullable=False)
    entidad = db.Column(db.String(50))
    entidad_id = db.Column(db.Integer)
    detalle = db.Column(db.Text)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(200))
    fecha = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "usuario": self.usuario_nombre or "Sistema",
            "accion": self.accion,
            "entidad": self.entidad,
            "detalle": self.detalle,
            "fecha": self.fecha.isoformat()
        }


class AlertaSistema(db.Model):
    """Alertas automáticas por inconsistencias"""
    __tablename__ = 'alerta_sistema'
    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(50), nullable=False)
    titulo = db.Column(db.String(200), nullable=False)
    mensaje = db.Column(db.Text, nullable=False)
    entidad = db.Column(db.String(50))
    entidad_id = db.Column(db.Integer)
    leida = db.Column(db.Boolean, default=False)
    resuelta = db.Column(db.Boolean, default=False)
    creada_en = db.Column(db.DateTime, default=datetime.utcnow)
    resuelta_en = db.Column(db.DateTime)

    def to_dict(self):
        return {
            "id": self.id,
            "tipo": self.tipo,
            "titulo": self.titulo,
            "mensaje": self.mensaje,
            "entidad": self.entidad,
            "leida": self.leida,
            "resuelta": self.resuelta,
            "creada_en": self.creada_en.isoformat()
        }