# models.py
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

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