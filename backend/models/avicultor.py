from .db import db

class Avicultor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    cedula = db.Column(db.String(50), nullable=False)
    telefono = db.Column(db.String(50), nullable=False)
    correo = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(200), nullable=True)
    lote_asignado = db.Column(db.String(120), nullable=False)
    estado = db.Column(db.String(20), nullable=False, default='activo')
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
