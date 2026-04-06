from .db import db

class Proveedor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    contacto = db.Column(db.String(100), nullable=False)
    direccion = db.Column(db.String(200), nullable=False)
    calificacion = db.Column(db.Integer, nullable=True)
    correo = db.Column(db.String(120), unique=True, nullable=True)
    password = db.Column(db.String(200), nullable=True)

    # Relación con sus productos
    productos = db.relationship('Producto', backref='proveedor', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "contacto": self.contacto,
            "direccion": self.direccion,
            "calificacion": self.calificacion,
            "correo": self.correo
        }
