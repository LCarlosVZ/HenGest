from .db import db

class Veterinario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    cedula = db.Column(db.String(50), nullable=False)
    telefono = db.Column(db.String(50), nullable=False)
    correo = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(200), nullable=True)
    especialidad = db.Column(db.String(120), nullable=True)
    estado = db.Column(db.String(20), nullable=False, default='activo')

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
